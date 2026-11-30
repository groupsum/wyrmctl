from __future__ import annotations

from copy import deepcopy

import pytest

from wyrmctl.models import DesiredAccessList, DesiredState, ExistingState
from wyrmctl.planner import compute_plan
from wyrmctl.profile import NPMCTL_PROFILE, use_profile
from wyrmctl.schema import Capabilities

FULL_OPENAPI = {
    "openapi": "3.0.0",
    "info": {"version": "2.10.4"},
    "paths": {
        "/nginx/proxy-hosts": {"get": {}, "post": {}},
        "/nginx/proxy-hosts/{id}": {"get": {}, "put": {}, "delete": {}},
        "/nginx/certificates": {"get": {}, "post": {}},
        "/nginx/certificates/request": {"post": {}},
        "/nginx/certificates/{certificate_id}/renew": {"post": {}},
        "/nginx/certificates/{id}": {"get": {}, "put": {}, "delete": {}},
        "/nginx/access-lists": {"get": {}, "post": {}},
        "/nginx/access-lists/{id}": {"get": {}, "put": {}, "delete": {}},
    },
}


def test_capabilities_detect_full_crud() -> None:
    caps = Capabilities.from_openapi(FULL_OPENAPI)
    assert caps.proxy_hosts.create
    assert caps.proxy_hosts.update
    assert caps.proxy_hosts.delete
    assert caps.certificates.update
    assert caps.certificate_request
    assert caps.certificate_renew
    assert caps.access_lists.delete


def test_capabilities_fail_closed_when_item_paths_absent() -> None:
    spec = {"openapi": "3.0.0", "paths": {"/nginx/proxy-hosts": {"get": {}, "post": {}}}}
    caps = Capabilities.from_openapi(spec)
    assert caps.proxy_hosts.create
    assert not caps.proxy_hosts.update
    assert not caps.proxy_hosts.delete
    assert not caps.certificate_request
    assert not caps.certificate_renew


@pytest.mark.parametrize("properties", [{"name": {"type": "string"}}, None])
def test_npmctl_blocks_owned_access_lists_when_stock_api_excludes_meta(properties) -> None:
    openapi = deepcopy(FULL_OPENAPI)
    request_schema = {"additionalProperties": False, "properties": properties}
    openapi["paths"]["/nginx/access-lists"]["post"]["requestBody"] = {
        "content": {"application/json": {"schema": request_schema}}
    }
    assert Capabilities.from_openapi(openapi).access_lists.create
    with use_profile(NPMCTL_PROFILE):
        caps = Capabilities.from_openapi(openapi)
        assert caps.access_lists.list and caps.access_lists.get
        assert not caps.access_lists.create and not caps.access_lists.update and not caps.access_lists.delete
        desired = DesiredState(
            access_lists=(
                DesiredAccessList(
                    name="private",
                    meta={"managed_by": "npmctl", "owner": "site-a", "resource_id": "acl.private"},
                ),
            ),
        )
        plan = compute_plan(desired=desired, existing=ExistingState(), capabilities=caps)
        assert not plan.operations
        assert [conflict.code for conflict in plan.conflicts] == ["access_list_metadata_unsupported"]
        assert "access_list_id" in plan.conflicts[0].message


def test_npmctl_preserves_access_list_support_on_permissive_apis() -> None:
    openapi = deepcopy(FULL_OPENAPI)
    with use_profile(NPMCTL_PROFILE):
        assert Capabilities.from_openapi(openapi).access_lists.create
        openapi["paths"]["/nginx/access-lists"]["post"]["requestBody"] = {
            "content": {"application/json": {"schema": {"additionalProperties": False, "properties": {"meta": {}}}}}
        }
        assert Capabilities.from_openapi(openapi).access_lists.create
        openapi["paths"]["/nginx/access-lists"]["post"]["requestBody"]["content"]["application/json"]["schema"] = {
            "type": "object"
        }
        assert Capabilities.from_openapi(openapi).access_lists.create
