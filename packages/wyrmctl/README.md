# wyrmctl

<!-- readme-standards:begin branding -->
<p align="center"><a href="https://github.com/groupsum/wyrmctl"><img src="https://raw.githubusercontent.com/groupsum/wyrmctl/master/docs/images/marketing/npmctl-architecture-infographic.png" alt="Wyrmctl architecture diagram" width="300"></a></p>
<p align="center"><strong>wyrmctl</strong></p>
<p align="center">Owner-scoped plan/apply/adopt controller for Nginx Proxy Manager resources.</p>
<p align="center">
<a href="https://pypi.org/project/wyrmctl/"><img alt="pypi: wyrmctl" src="https://img.shields.io/pypi/v/wyrmctl?labelColor=1E293B&amp;color=1D4ED8"></a>
<a href="https://github.com/groupsum/wyrmctl/blob/master/packages/wyrmctl/pyproject.toml"><img alt="Source version: 0.4.10" src="https://img.shields.io/static/v1?label=Source%20version&amp;message=0.4.10&amp;labelColor=1E293B&amp;color=4338CA"></a>
<a href="https://github.com/groupsum/wyrmctl/blob/master/packages/wyrmctl/pyproject.toml"><img alt="Python: &gt;=3.10,&lt;3.15" src="https://img.shields.io/static/v1?label=Python&amp;message=%3E%3D3.10%2C%3C3.15&amp;labelColor=1E293B&amp;color=0F766E"></a>
<a href="https://github.com/groupsum/wyrmctl/blob/master/packages/wyrmctl/pyproject.toml"><img alt="Layer: cli" src="https://img.shields.io/static/v1?label=Layer&amp;message=cli&amp;labelColor=1E293B&amp;color=6D28D9"></a>
<a href="https://github.com/groupsum/wyrmctl/blob/master/packages/wyrmctl/README.md#lifecycle-and-migration"><img alt="Lifecycle: active" src="https://img.shields.io/static/v1?label=Lifecycle&amp;message=active&amp;labelColor=1E293B&amp;color=166534"></a>
<a href="https://github.com/groupsum/wyrmctl/blob/master/packages/wyrmctl/LICENSE"><img alt="License: Apache-2.0" src="https://img.shields.io/static/v1?label=License&amp;message=Apache-2.0&amp;labelColor=1E293B&amp;color=86198F"></a>
<a href="https://github.com/groupsum/wyrmctl/blob/master/packages/wyrmctl/README.md#notices"><img alt="Notice: not required" src="https://img.shields.io/static/v1?label=Notice&amp;message=not%20required&amp;labelColor=1E293B&amp;color=475569"></a>
</p>
<p align="center">
<a href="https://pypi.org/project/wyrmctl/"><img alt="Monthly PyPI downloads: wyrmctl" src="https://img.shields.io/pypi/dm/wyrmctl?labelColor=1E293B&amp;color=0E7490"></a>
<a href="https://github.com/groupsum/wyrmctl/blob/master/packages/wyrmctl/README.md"><img alt="README hits: wyrmctl" src="https://hits.sh/github.com/groupsum/wyrmctl/packages/wyrmctl/README.md.svg?label=README%20hits&amp;labelColor=1E293B&amp;color=0E7490"></a>
</p>
<p align="center">
<a href="https://github.com/groupsum/wyrmctl/actions/workflows/ci.yml"><img alt="README standards: CI gate" src="https://img.shields.io/static/v1?label=README%20standards&amp;message=CI%20gate&amp;labelColor=1E293B&amp;color=1D4ED8"></a>
<a href="https://github.com/groupsum/wyrmctl/actions/workflows/ci.yml"><img alt="Tests: repository CI" src="https://img.shields.io/static/v1?label=Tests&amp;message=repository%20CI&amp;labelColor=1E293B&amp;color=0F766E"></a>
<a href="https://github.com/groupsum/wyrmctl/blob/master/packages/wyrmctl/README.md#certification-status"><img alt="Certification: not certified" src="https://img.shields.io/static/v1?label=Certification&amp;message=not%20certified&amp;labelColor=1E293B&amp;color=92400E"></a>
<a href="https://github.com/groupsum/wyrmctl/blob/master/AGENTS.md"><img alt="Governance: repository policy" src="https://img.shields.io/static/v1?label=Governance&amp;message=repository%20policy&amp;labelColor=1E293B&amp;color=4338CA"></a>
<a href="https://github.com/groupsum/wyrmctl/blob/master/packages/wyrmctl/tests/unit/test_cli_versioning.py"><img alt="Evidence: test suite" src="https://img.shields.io/static/v1?label=Evidence&amp;message=test%20suite&amp;labelColor=1E293B&amp;color=6D28D9"></a>
</p>
<p align="center"><a href="#overview">Overview</a> · <a href="#installation">Installation</a> · <a href="#quick-start">Quick Start</a> · <a href="#usage">Usage</a> · <a href="#public-api-and-import-surfaces">API</a> · <a href="#contributing">Contributing</a> · <a href="#governance">Governance</a> · <a href="#license">License</a></p>
<!-- readme-standards:end branding -->

---

## Overview

### Summary

Wyrmctl is the Python CLI for declarative, owner-scoped Nginx Proxy Manager automation. It reconciles proxy hosts, certificates, access lists, redirections, streams, users, and settings.

### Why This Package

- Owner-scoped reconciliation instead of global mutable state
- Explicit `plan`, `apply`, and `adopt` flows instead of ad hoc API scripting
- Safe reference handling for certificates and access lists
- Fail-closed behavior when the target NPM schema does not support a required operation
- CLI-first workflows that fit GitOps, CI, and controlled repair operations
- Independently versioned contracts, reproducibility lockfiles, and immutable reviewed plan artifacts
- Transactional adjacent migrations with backups, chained ledgers, leases, and explicit recovery classification

### When to Use

Use Wyrmctl from a local shell or CI when you need repeatable plan and apply workflows against Nginx Proxy Manager. The Wyrmctl CLI is part of the [Portwyrm project](https://github.com/groupsum/portwyrm), which provides the service and control plane.

### Features

Validate and migrate desired state offline, inspect API capabilities, export immutable plan artifacts, and load optional DNS providers. Review adoption, transfer, and prune operations through their explicit workflows.

### Non-Goals

Run the reverse proxy separately through Nginx Proxy Manager or Portwyrm. The CLI invokes an existing API and scopes reconciliation to explicitly managed resources.

---

## Getting Started

### Prerequisites

Use Python 3.10 through 3.14. Live operations need a reachable Nginx Proxy Manager API and an account authorized to manage the relevant resources.

### Installation

Install the system-facing CLI in an isolated tool environment with `pipx install wyrmctl` or `uv tool install wyrmctl`. To use the checkout, run `uv sync --all-packages`.

#### uv

<!-- readme-standards:begin installation.uv -->
```bash
uv add wyrmctl
```
<!-- readme-standards:end installation.uv -->

#### pip

<!-- readme-standards:begin installation.pip -->
```bash
python -m pip install wyrmctl
```
<!-- readme-standards:end installation.pip -->

#### Poetry

<!-- readme-standards:begin installation.poetry -->
```bash
poetry add wyrmctl
```
<!-- readme-standards:end installation.poetry -->

### Quick Start

#### Example

<!-- readme-standards:begin example.quick-start -->
Source: [examples/quick_start.py](https://github.com/groupsum/wyrmctl/blob/master/packages/wyrmctl/examples/quick_start.py).

```python
from wyrmctl.cli import main

raise SystemExit(main(["--help"]))
```
<!-- readme-standards:end example.quick-start -->

#### Expected Result

The command prints Wyrmctl’s help and exits successfully without opening an API connection.

---

## Usage

### Common Workflows

<!-- readme-standards:begin example.usage -->
Source: [examples/usage.py](https://github.com/groupsum/wyrmctl/blob/master/packages/wyrmctl/examples/usage.py).

```python
from wyrmctl.cli import main

raise SystemExit(main(["--output", "json", "contract", "list"]))
```
<!-- readme-standards:end example.usage -->

The example lists the contracts known to the installed CLI in JSON. Validate YAML before connecting to the live API.

Validate desired state without touching the API:

```bash
wyrmctl validate ./desired-state
wyrmctl --output json validate ./desired-state
```

Plan owner-scoped changes:

```bash
wyrmctl plan ./desired-state --owner workload-a
```

Apply a clean plan:

```bash
wyrmctl apply ./desired-state --owner workload-a
```

Adopt unmanaged matching resources:

```bash
wyrmctl adopt ./desired-state --owner workload-a
wyrmctl adopt ./desired-state --owner workload-a --allow-field-drift
```

**Desired state**

Every managed resource needs wyrmctl ownership metadata:

```yaml
apiVersion: wyrmctl.com/v1
schemaVersion: 2
proxy_hosts:
  - domain_names: [app.example.com]
    forward_scheme: http
    forward_host: app
    forward_port: 3000
    meta:
      managed_by: wyrmctl
      owner: workload-a
      resource_id: proxy.app
```

References use `resource_id` values:

```yaml
apiVersion: wyrmctl.com/v1
schemaVersion: 2
certificates:
  - name: wildcard-example
    domain_names: ["*.example.com", example.com]
    certificate_type: letsencrypt
    api_payload:
      provider: letsencrypt
    meta:
      managed_by: wyrmctl
      owner: workload-a
      resource_id: cert.wildcard-example
access_lists:
  - name: private-admins
    api_payload:
      satisfy_any: 0
      items: []
      clients: []
    meta:
      managed_by: wyrmctl
      owner: workload-a
      resource_id: acl.private-admins
proxy_hosts:
  - domain_names: [app.example.com]
    forward_host: app
    forward_port: 3000
    certificate_ref: cert.wildcard-example
    access_list_ref: acl.private-admins
    ssl_forced: 1
    allow_websocket_upgrade: 1
    caching_enabled: 1
    block_exploits: 1
    meta:
      managed_by: wyrmctl
      owner: workload-a
      resource_id: proxy.app
```

### Configuration

Set Nginx Proxy Manager API credentials as environment variables:

```bash
export NPM_BASE_URL=http://127.0.0.1:81/api
export NPM_IDENTITY=admin@example.com
export NPM_SECRET=changeme
```

Or pass them directly:

```bash
wyrmctl --base-url http://127.0.0.1:81/api --identity admin@example.com --secret changeme health
```

### Error Handling

Exit code 1 signals a plan conflict, 2 signals usage, validation, or migration failure, 3 signals an API error, and 4 signals an unavailable API capability. Resolve the reported error before retrying apply.

### Best Practices

Give every resource a stable owner and resource ID. Review the plan and confirm the target repository, environment, and commit before applying its artifact.

---

## Package Boundary

### What It Owns

Wyrmctl owns the desired-state definitions and operator workflow for Wyrmctl-managed resources. Nginx Proxy Manager maintains live proxy and access configuration.

### Public API and Import Surfaces

Automation can use the `wyrmctl` console script, the versioned artifact formats, and structured output. Python callers can invoke `wyrmctl.cli.main` with an explicit argument list.

### Entry Points

<!-- readme-standards:begin entry-points -->
- `console_scripts` → `wyrmctl` → `wyrmctl.cli:main`
<!-- readme-standards:end entry-points -->

### Injected Dependencies

The CLI uses the configured Nginx Proxy Manager API and its OpenAPI capabilities. DNS operations load installed providers through Python package entry points.

### Protocol Consumers

CI pipelines consume JSON command results and plan artifacts. The CLI consumes Nginx Proxy Manager HTTP endpoints and the Wyrmctl DNS provider protocol.

### Extensions

DNS packages register providers under `wyrmctl.dns_providers`. See the [provider contracts and capabilities](https://github.com/groupsum/wyrmctl/blob/master/docs/dns-providers.md).

---

## Operations and Readiness

### Operational Requirements

Run the CLI in an environment that can reach the Nginx Proxy Manager API. Install the relevant provider in the same environment when applying DNS changes.

### Health and Observability

Run `wyrmctl health` to check API access, `wyrmctl schema check` to verify endpoint coverage, and `wyrmctl dns doctor --provider NAME` to troubleshoot provider configuration.

### Security and Resource Limits

Store service credentials as environment secrets. Require explicit ownership and review conflicts before apply. Use adoption and pruning only for the selected owner.

### Compatibility

`wyrmctl` supports Python `3.10`, `3.11`, `3.12`, `3.13`, and `3.14`.

The native `wyrmctl` profile uses `wyrmctl.*` contracts. Existing Nginx Proxy Manager workflows may continue to use the compatibility profile documented in the [CLI guide](https://github.com/groupsum/wyrmctl/blob/master/docs/cli.md).

---

## Verification

### Tests

Run `uv run pytest` from the repository checkout. See the [test workflow](https://github.com/groupsum/wyrmctl/actions/workflows/ci.yml) for the hosted checks.

### Certification Status

The repository runs GitHub Actions quality and live Nginx Proxy Manager gates. It does not claim independent certification.

### Evidence

The [versioned CLI tests](https://github.com/groupsum/wyrmctl/blob/master/packages/wyrmctl/tests/unit/test_cli_versioning.py) cover contract commands, repository validation, and plan artifact behavior.

---

## FAQ

### Why

**Why review a plan first?**

It shows the proposed owner-scoped operations and exposes collisions before apply.

### How

**How are existing manual resources adopted?**

Run `wyrmctl adopt` explicitly for a compatible resource and the intended owner. Later plans use the resulting ownership metadata.

### When

**When does Wyrmctl issue a certificate?**

It issues missing desired certificates when the configured provider and API support issuance. Renewal follows the certificate reconcile policy.

---

## Documentation and Related Packages

### More Documentation

- Related PyPI package: https://pypi.org/project/wyrmctl-namecheap/
- Repository: https://github.com/groupsum/wyrmctl
- Examples: https://github.com/groupsum/wyrmctl/tree/master/examples/desired-state
- Docs: https://github.com/groupsum/wyrmctl/tree/master/docs

### Related Packages

Install [wyrmctl](https://pypi.org/project/wyrmctl/) for the CLI. See the [DNS provider comparison](https://github.com/groupsum/wyrmctl/blob/master/docs/dns-providers.md) to choose a provider and configure its credentials.

### Project Links

<!-- readme-standards:begin project-links -->
- [Documentation](https://github.com/groupsum/wyrmctl/tree/master/docs)
- [Homepage](https://github.com/groupsum/wyrmctl)
- [Issues](https://github.com/groupsum/wyrmctl/issues)
- [Repository](https://github.com/groupsum/wyrmctl)
- [pypi: wyrmctl](https://pypi.org/project/wyrmctl/)
<!-- readme-standards:end project-links -->

---

## Contributing

### How to Contribute

Open an issue or pull request in the Wyrmctl repository. Include a reproducible desired-state example for reconciliation changes and the checks you ran.

### Development Setup

From the workspace root, run `uv sync --all-packages`, then run `uv run pytest` and the README Standards check.

### Notes for Maintainers

Run `uv run readme-standards render --all --write` after changing a manifest or an example. Run `uv run readme-standards check --all` before release.

---

## Governance

### Ownership and Decision Making

The GroupSum Wyrmctl repository maintainers review changes to reconciliation behavior, release metadata, and supported provider contracts.

### Standards and Policies

Follow the repository’s [contributor guidance](https://github.com/groupsum/wyrmctl/blob/master/AGENTS.md) and the [versioned desired-state and artifact contracts](https://github.com/groupsum/wyrmctl/tree/master/schemas).

### Lifecycle and Migration

Wyrmctl is maintained as a beta CLI. Use `wyrmctl migrate PATH --check` before changing desired-state versions and review the [migration guide](https://github.com/groupsum/wyrmctl/blob/master/docs/schema-migrations.md).

---

## License and Attribution

### License

<!-- readme-standards:begin license -->
Licensed under `Apache-2.0`. See [LICENSE](https://github.com/groupsum/wyrmctl/blob/master/packages/wyrmctl/LICENSE).
<!-- readme-standards:end license -->

### Notices

<!-- readme-standards:begin notices -->
No separate NOTICE file is declared. Review the license and bundled third-party attributions.
<!-- readme-standards:end notices -->
