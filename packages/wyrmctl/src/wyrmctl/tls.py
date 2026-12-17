"""Desired TLS policy and native PortWyrm capability checks."""

from typing import Any
from wyrmctl.errors import ValidationError

GROUPS = (
    "X25519MLKEM768",
    "SecP256r1MLKEM768",
    "SecP384r1MLKEM1024",
    "X25519",
    "secp256r1",
    "secp384r1",
    "MLKEM512",
    "MLKEM768",
    "MLKEM1024",
)
POLICIES = ("inherit", "system_default", "classical_only", "hybrid_preferred", "hybrid_required", "custom")


def parse_policy(value: Any) -> dict[str, Any]:
    if not isinstance(value, dict) or value.get("policy") not in POLICIES:
        raise ValidationError("invalid tls_key_exchange policy")
    if value["policy"] != "custom":
        if set(value) != {"policy"}:
            raise ValidationError("only custom accepts TLS groups")
        return dict(value)
    groups = value.get("groups")
    if (
        set(value) != {"policy", "groups"}
        or not isinstance(groups, list)
        or not groups
        or any(g not in GROUPS for g in groups)
        or len(groups) != len(set(groups))
    ):
        raise ValidationError("custom requires an ordered list of distinct supported TLS groups")
    return {"policy": "custom", "groups": list(groups)}


def supported(value: dict[str, Any], caps: dict[str, Any]) -> bool:
    policies = caps.get("supported_policies")
    groups = caps.get("supported_groups")
    return (
        caps.get("supported") is True
        and isinstance(policies, list)
        and value["policy"] in policies
        and isinstance(groups, list)
        and all(isinstance(group, str) for group in groups)
        and (value["policy"] != "hybrid_required" or bool(set(groups).intersection(GROUPS[:3])))
        and all(group in groups for group in value.get("groups", []))
    )


def listener_policy(value: dict[str, Any], caps: dict[str, Any]):
    """Compare the listener group list and hybrid priority tier, without changing any host."""
    if value["policy"] == "inherit":
        value = caps["default_config"]
    policy = value["policy"]
    enabled = caps["supported_groups"]
    classical = GROUPS[3:6]
    presets = {
        "system_default": (),
        "hybrid_required": GROUPS[:2],
        "hybrid_preferred": GROUPS[:2] + classical,
        "classical_only": classical,
    }
    groups = tuple(g for g in presets.get(policy, value.get("groups", ())) if g in enabled)
    prefer = (
        policy == "hybrid_preferred"
        and bool(set(groups).intersection(GROUPS[:2]))
        and bool(set(groups).intersection(classical))
    )
    return groups, prefer
