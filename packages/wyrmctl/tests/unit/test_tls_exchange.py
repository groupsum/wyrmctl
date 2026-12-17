from dataclasses import replace
import pytest
from wyrmctl.models import DesiredProxyHost, DesiredState, ExistingState, ExistingResource
from wyrmctl.planner import compute_plan
from wyrmctl.schema import Capabilities
from wyrmctl.errors import ValidationError

HOST = dict(
    domain_names=["test.example.com"],
    forward_host="web",
    forward_port=8080,
    certificate_id=1,
    meta=dict(managed_by="wyrmctl", owner="example", resource_id="proxy.test"),
)


def parse(**kwargs):
    return DesiredProxyHost.from_mapping({**HOST, **kwargs}, path="host")


@pytest.mark.parametrize(
    "value",
    [
        None,
        {},
        {"policy": "custom", "groups": []},
        {"policy": "custom", "groups": ["X25519", "X25519"]},
        {"policy": "custom", "groups": ["X25519Kyber768Draft00"]},
        {"policy": "inherit", "groups": []},
    ],
)
def test_invalid_policy(value):
    with pytest.raises(ValidationError):
        parse(tls_key_exchange=value)


def test_policy_capabilities_and_drift():
    plain = parse()
    assert "tls_key_exchange" not in plain.to_payload()
    policy = {"policy": "hybrid_required"}
    strict = parse(tls_key_exchange=policy)
    existing = ExistingState(proxy_hosts=(ExistingResource.from_proxy_host(dict(strict.to_payload(), id=1)),))
    legacy = Capabilities.full_for_tests()
    caps = replace(
        legacy,
        tls_key_exchange=dict(
            supported=True, supported_groups=["X25519MLKEM768"], supported_policies=["inherit", "hybrid_required"]
        ),
    )

    def plan(host, c=caps):
        return compute_plan(desired=DesiredState(proxy_hosts=(host,)), existing=existing, capabilities=c)

    assert plan(strict, legacy).conflicts
    assert not plan(strict).conflicts
    assert plan(plain).operations[0].action.value == "noop"
    assert plan(parse(tls_key_exchange={"policy": "inherit"})).operations[0].action.value == "update"
    assert caps.api_profile != legacy.api_profile

    from wyrmctl.apply import ApplyEngine
    from wyrmctl.errors import ConflictError

    engine = ApplyEngine(client=None, capabilities=caps)
    assert engine.apply(plan(strict)).applied
    with pytest.raises(ConflictError):
        ApplyEngine(client=None, capabilities=legacy).apply(plan(strict))


def test_native_capabilities(monkeypatch):
    from wyrmctl.client.base import NpmClient
    from wyrmctl.models import DesiredGenericResource, ResourceKind

    client = NpmClient(base_url="http://localhost", identity="test", secret="test")
    monkeypatch.setattr(Capabilities, "from_openapi", lambda _: Capabilities.full_for_tests())
    policy = {"policy": "custom", "groups": ["MLKEM768", "X25519"]}
    assert parse(tls_key_exchange=policy).to_payload()["tls_key_exchange"] == policy
    native = {
        "provider": "portwyrm",
        "quic_sni_passthrough": {"supported": True, "tls_termination": False},
        "tls_key_exchange": {"supported": True},
    }
    monkeypatch.setattr(client, "_request", lambda *args, **kwargs: native)
    assert client.capabilities().tls_key_exchange == {"supported": True}
    with pytest.raises(ValidationError, match="terminating"):
        DesiredGenericResource.from_mapping(
            ResourceKind.QUIC_PASSTHROUGH_HOST, {"meta": HOST["meta"], "tls_key_exchange": policy}, path="quic"
        )


def test_tls_requires_certificate():
    with pytest.raises(ValidationError, match="certificate"):
        parse(certificate_id=0, tls_key_exchange={"policy": "hybrid_required"})


def test_shared_listener():
    caps = replace(
        Capabilities.full_for_tests(),
        tls_key_exchange=dict(
            supported=True,
            shared_https_listener=True,
            default_config={"policy": "hybrid_preferred"},
            supported_policies=["hybrid_required", "custom", "inherit"],
            supported_groups=["X25519MLKEM768", "X25519"],
        ),
    )
    other = parse(domain_names=["other.example.com"], meta=dict(HOST["meta"], resource_id="proxy.other"))
    plain = parse()
    strict = parse(tls_key_exchange={"policy": "hybrid_required"})
    existing = ExistingState(proxy_hosts=(ExistingResource.from_proxy_host(dict(plain.to_payload(), id=1)),))

    def plan(*hosts):
        return compute_plan(desired=DesiredState(proxy_hosts=hosts), existing=existing, capabilities=caps)

    assert not plan(plain, other).conflicts
    assert not plan(strict).conflicts
    assert plan(strict, other).conflicts[0].code == "shared_tls_listener"
    assert not plan(parse(certificate_id=0)).conflicts
