from __future__ import annotations

import argparse
import json
from pathlib import Path
import yaml

from wyrmctl.artifacts import PlanArtifact, write_artifact
from wyrmctl.cli import _apply_plan_artifact, _dns_live_fingerprint, _write_plan_artifact, main
from wyrmctl.models import DesiredState, ExistingState
from wyrmctl.planner import Plan
from wyrmctl.profile import NPMCTL_PROFILE
from wyrmctl.repository import repository_document
from wyrmctl.schema import Capabilities


def test_versioned_cli_commands(tmp_path: Path, capsys) -> None:
    assert main(["--output", "json", "version"]) == 0
    assert json.loads(capsys.readouterr().out)["contracts"]["DesiredState"]["current"] == 3
    assert main(["--output", "json", "version"], profile=NPMCTL_PROFILE) == 0
    assert main(["--output", "json", "version"], profile=NPMCTL_PROFILE) == 0
    assert main(["--output", "json", "contract", "list"]) == 0
    assert main(["--output", "json", "contract", "show", "DesiredState"]) == 0

    artifact = PlanArtifact("id", "org/repo", "prod", "abc", "desired", "live", ())
    artifact_path = write_artifact(tmp_path / "plan.yaml", artifact.to_dict())
    assert main(["--output", "json", "contract", "check", str(artifact_path)]) == 0
    assert main(["--output", "json", "artifact", "inspect", str(artifact_path)]) == 0
    assert main(["--output", "json", "artifact", "digest", str(artifact_path)]) == 0

    directory = tmp_path / ".wyrmctl"
    directory.mkdir()
    (directory / "prod.yaml").write_text("x: 1", encoding="utf-8")
    repository_path = directory / "repository.yaml"
    repository_path.write_text(
        yaml.safe_dump(
            repository_document(
                "repo",
                owners=["owner"],
                environments={"production": {"main": "prod.yaml"}},
                domains=[],
            )
        ),
        encoding="utf-8",
    )
    assert main(["--output", "json", "repo", "validate", str(repository_path)]) == 0
    assert (
        main(
            [
                "--output",
                "json",
                "repo",
                "status",
                str(repository_path),
                "--environment",
                "production",
            ]
        )
        == 0
    )
    lock = {
        "apiVersion": "wyrmctl.com/v1",
        "kind": "NpmctlLock",
        "schemaVersion": 1,
        "metadata": {},
        "spec": {},
    }
    first = tmp_path / "first.yaml"
    second = tmp_path / "second.yaml"
    first.write_text(yaml.safe_dump(lock), encoding="utf-8")
    second.write_text(yaml.safe_dump(lock), encoding="utf-8")
    assert main(["--output", "json", "lock", "check", str(first), str(second)]) == 0
    lock["spec"]["changed"] = True
    second.write_text(yaml.safe_dump(lock), encoding="utf-8")
    assert main(["--output", "json", "lock", "check", str(first), str(second)]) == 1


class FakeClient:
    def __init__(self, **_kwargs) -> None:
        pass

    def capabilities(self) -> Capabilities:
        return Capabilities.full_for_tests()

    def existing_state(self, **_kwargs) -> ExistingState:
        return ExistingState()


def test_dns_live_fingerprint_covers_missing_and_available_providers() -> None:
    from wyrmctl.dns import DnsPlan, DnsPlanOperation
    from wyrmctl.models import PlanAction

    operation = DnsPlanOperation(
        PlanAction.NOOP,
        "namecheap",
        "example.com",
        "app",
        "A",
    )
    plan = DnsPlan(operations=(operation,))
    missing = _dns_live_fingerprint(plan, {})
    assert missing.startswith("sha256:")

    class Provider:
        def records(self, zone):
            assert zone == "example.com"
            return (
                {"name": "z", "type": "TXT", "value": "last"},
                {"name": "a", "type": "A", "value": "192.0.2.1"},
            )

    available = _dns_live_fingerprint(plan, {"namecheap": Provider()})
    assert available.startswith("sha256:")
    assert available != missing


def test_write_and_apply_empty_plan_artifact(tmp_path: Path, capsys, monkeypatch) -> None:
    capabilities = Capabilities.full_for_tests()
    plan = Plan((), (), 0)
    out = tmp_path / "generated.yaml"
    args = argparse.Namespace(
        command="plan",
        prune_owned=False,
        repository="org/repo",
        environment="prod",
        commit="abc",
        expires_at=None,
        artifact_out=str(out),
    )
    _write_plan_artifact(args, plan, DesiredState(schema_version=3), ExistingState(), capabilities)
    assert out.exists()
    apply_args = argparse.Namespace(
        artifact=str(out),
        repository="org/repo",
        environment="prod",
        commit="abc",
        output="json",
    )
    assert _apply_plan_artifact(apply_args, FakeClient()) == 0
    assert json.loads(capsys.readouterr().out)["result"]["applied"] is True
    args.prune_owned = True
    import pytest
    from wyrmctl.errors import ValidationError

    with pytest.raises(ValidationError, match="prune"):
        _write_plan_artifact(args, plan, DesiredState(), ExistingState(), capabilities)
    args.prune_owned = False
    from wyrmctl.dns import DnsPlan

    _write_plan_artifact(
        args,
        plan,
        DesiredState(schema_version=3),
        ExistingState(),
        capabilities,
        dns_plan=DnsPlan(),
        dns_providers={},
    )
    assert yaml.safe_load(out.read_text(encoding="utf-8"))["spec"]["dns"]["operations"] == []

    import wyrmctl.cli as cli

    monkeypatch.setattr(cli, "NpmClient", FakeClient)
    desired = tmp_path / "desired.yaml"
    desired.write_text(
        yaml.safe_dump(
            {
                "apiVersion": "wyrmctl.com/v1",
                "kind": "DesiredState",
                "schemaVersion": 3,
                "metadata": {},
                "spec": {},
            }
        ),
        encoding="utf-8",
    )
    common = ["--base-url", "http://npm", "--identity", "user", "--secret", "secret", "--output", "json"]
    assert main(common + ["apply", str(desired), "--artifact", str(out)]) == 2
    assert main(common + ["apply"]) == 2
    generated = tmp_path / "cli-plan.yaml"
    assert (
        main(
            common
            + [
                "plan",
                str(desired),
                "--artifact-out",
                str(generated),
                "--repository",
                "org/repo",
                "--environment",
                "prod",
                "--commit",
                "abc",
            ]
        )
        == 0
    )
    assert generated.exists()
    assert (
        main(
            common
            + ["apply", "--artifact", str(out), "--repository", "org/repo", "--environment", "prod", "--commit", "abc"]
        )
        == 0
    )


def test_apply_artifact_writes_requested_evidence_only_after_success(tmp_path: Path, capsys, monkeypatch) -> None:
    from wyrmctl import cli
    from wyrmctl.artifacts import artifact_digest, read_artifact
    from wyrmctl.models import ExistingResource, PlanAction, ResourceKind
    from wyrmctl.planner import PlanOperation

    monkeypatch.setattr(cli, "NpmClient", FakeClient)
    existing = ExistingResource.from_proxy_host({"id": 1, "domain_names": ["example.test"]})
    plan = Plan(
        (PlanOperation(PlanAction.NOOP, ResourceKind.PROXY_HOST, existing=existing, reason="private data"),), (), 0
    )
    path = tmp_path / "plan.json"
    args = argparse.Namespace(
        command="plan",
        prune_owned=False,
        repository="org/repo",
        environment="prod",
        commit="abc",
        expires_at=None,
        artifact_out=path,
    )
    _write_plan_artifact(args, plan, DesiredState(schema_version=3), ExistingState(), Capabilities.full_for_tests())
    digest = artifact_digest(read_artifact(path, strict=True))
    evidence = tmp_path / "reports"
    report, audit, rollback = (evidence / f"{name}.json" for name in ("apply", "audit", "rollback"))
    command = [
        "--base-url",
        "http://npm",
        "--identity",
        "user",
        "--secret",
        "secret",
        "--output",
        "json",
        "apply",
        "--artifact",
        str(path),
        "--repository",
        "org/repo",
        "--environment",
        "prod",
    ]
    flags = ["--report", str(report), "--audit-log", str(audit), "--rollback-plan", str(rollback)]
    assert main(command + flags + ["--commit", "wrong"]) != 0
    assert main(command + ["--report", str(path), "--commit", "abc"]) != 0
    assert main(command + ["--report", str(audit), "--audit-log", str(audit), "--commit", "abc"]) != 0
    assert not evidence.exists()
    capsys.readouterr()
    assert main(command + flags + ["--commit", "abc", "--validate-output"]) == 0
    assert json.loads(capsys.readouterr().out)["artifact"] == digest
    body = read_artifact(report, strict=True)
    record, undo = (json.loads(file.read_text()) for file in (audit, rollback))
    assert body["kind"] == "ApplyReport"
    assert body["spec"]["planArtifactDigest"] == record["planArtifactDigest"] == undo["planArtifactDigest"] == digest
    assert body["metadata"]["completedAt"] == record["completedAt"] == undo["completedAt"]
    assert body["spec"]["results"] == [{"action": "noop", "operationIndex": 0, "scope": "proxy"}]
    assert record["summary"] == {"proxyApplied": True, "dnsApplied": True, "proxyMutations": 0, "dnsMutations": 0}
    assert undo["steps"] == []
    assert "private data" not in json.dumps([body, record, undo])


def test_apply_artifact_recovery_steps_reference_protected_plan() -> None:
    from wyrmctl.apply import ApplyResult
    from wyrmctl.dns import DnsApplyResult
    from wyrmctl.operational import artifact_apply_evidence

    artifact = PlanArtifact(
        "id",
        "org/repo",
        "prod",
        "abc",
        "desired",
        "live",
        ({"action": "create"}, {"action": "update", "existing": {"raw": "private data"}}),
        dns_operations=({"action": "update", "desired": {"value": "private data"}},),
    )
    evidence = artifact_apply_evidence(
        artifact, ApplyResult(True, [{}, {}]), DnsApplyResult(True, [{"raw": "private data"}])
    )
    assert evidence["rollback_plan"]["steps"] == [
        {"action": "restore", "scope": "dns", "operationIndex": 0},
        {"action": "restore", "scope": "proxy", "operationIndex": 1},
        {"action": "delete", "scope": "proxy", "operationIndex": 0},
    ]
    assert "private data" not in json.dumps(evidence)
