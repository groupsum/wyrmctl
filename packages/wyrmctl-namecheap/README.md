# wyrmctl-namecheap

<!-- readme-standards:begin branding -->
<p align="center"><a href="https://github.com/groupsum/wyrmctl"><img src="https://raw.githubusercontent.com/groupsum/wyrmctl/master/docs/images/marketing/npmctl-architecture-infographic.png" alt="Wyrmctl architecture diagram" width="300"></a></p>
<p align="center"><strong>wyrmctl-namecheap</strong></p>
<p align="center">Namecheap DNS provider extension for wyrmctl.</p>
<p align="center">
<a href="https://pypi.org/project/wyrmctl-namecheap/"><img alt="pypi: wyrmctl-namecheap" src="https://img.shields.io/pypi/v/wyrmctl-namecheap?labelColor=1E293B&amp;color=1D4ED8"></a>
<a href="https://github.com/groupsum/wyrmctl/blob/master/packages/wyrmctl-namecheap/pyproject.toml"><img alt="Source version: 0.4.10" src="https://img.shields.io/static/v1?label=Source%20version&amp;message=0.4.10&amp;labelColor=1E293B&amp;color=4338CA"></a>
<a href="https://github.com/groupsum/wyrmctl/blob/master/packages/wyrmctl-namecheap/pyproject.toml"><img alt="Python: &gt;=3.10,&lt;3.15" src="https://img.shields.io/static/v1?label=Python&amp;message=%3E%3D3.10%2C%3C3.15&amp;labelColor=1E293B&amp;color=0F766E"></a>
<a href="https://github.com/groupsum/wyrmctl/blob/master/packages/wyrmctl-namecheap/pyproject.toml"><img alt="Layer: dns-provider" src="https://img.shields.io/static/v1?label=Layer&amp;message=dns-provider&amp;labelColor=1E293B&amp;color=6D28D9"></a>
<a href="https://github.com/groupsum/wyrmctl/blob/master/packages/wyrmctl-namecheap/README.md#lifecycle-and-migration"><img alt="Lifecycle: active" src="https://img.shields.io/static/v1?label=Lifecycle&amp;message=active&amp;labelColor=1E293B&amp;color=166534"></a>
<a href="https://github.com/groupsum/wyrmctl/blob/master/packages/wyrmctl-namecheap/LICENSE"><img alt="License: Apache-2.0" src="https://img.shields.io/static/v1?label=License&amp;message=Apache-2.0&amp;labelColor=1E293B&amp;color=86198F"></a>
<a href="https://github.com/groupsum/wyrmctl/blob/master/packages/wyrmctl-namecheap/README.md#notices"><img alt="Notice: not required" src="https://img.shields.io/static/v1?label=Notice&amp;message=not%20required&amp;labelColor=1E293B&amp;color=475569"></a>
</p>
<p align="center">
<a href="https://pypi.org/project/wyrmctl-namecheap/"><img alt="Monthly PyPI downloads: wyrmctl-namecheap" src="https://img.shields.io/pypi/dm/wyrmctl-namecheap?labelColor=1E293B&amp;color=0E7490"></a>
<a href="https://github.com/groupsum/wyrmctl/blob/master/packages/wyrmctl-namecheap/README.md"><img alt="README hits: wyrmctl-namecheap" src="https://hits.sh/github.com/groupsum/wyrmctl/packages/wyrmctl-namecheap/README.md.svg?label=README%20hits&amp;labelColor=1E293B&amp;color=0E7490"></a>
</p>
<p align="center">
<a href="https://github.com/groupsum/wyrmctl/actions/workflows/ci.yml"><img alt="README standards: CI gate" src="https://img.shields.io/static/v1?label=README%20standards&amp;message=CI%20gate&amp;labelColor=1E293B&amp;color=1D4ED8"></a>
<a href="https://github.com/groupsum/wyrmctl/actions/workflows/ci.yml"><img alt="Tests: repository CI" src="https://img.shields.io/static/v1?label=Tests&amp;message=repository%20CI&amp;labelColor=1E293B&amp;color=0F766E"></a>
<a href="https://github.com/groupsum/wyrmctl/blob/master/packages/wyrmctl-namecheap/README.md#certification-status"><img alt="Certification: not certified" src="https://img.shields.io/static/v1?label=Certification&amp;message=not%20certified&amp;labelColor=1E293B&amp;color=92400E"></a>
<a href="https://github.com/groupsum/wyrmctl/blob/master/AGENTS.md"><img alt="Governance: repository policy" src="https://img.shields.io/static/v1?label=Governance&amp;message=repository%20policy&amp;labelColor=1E293B&amp;color=4338CA"></a>
<a href="https://github.com/groupsum/wyrmctl/blob/master/packages/wyrmctl-namecheap/tests/test_namecheap.py"><img alt="Evidence: test suite" src="https://img.shields.io/static/v1?label=Evidence&amp;message=test%20suite&amp;labelColor=1E293B&amp;color=6D28D9"></a>
</p>
<p align="center"><a href="#overview">Overview</a> · <a href="#installation">Installation</a> · <a href="#quick-start">Quick Start</a> · <a href="#usage">Usage</a> · <a href="#public-api-and-import-surfaces">API</a> · <a href="#contributing">Contributing</a> · <a href="#governance">Governance</a> · <a href="#license">License</a></p>
<!-- readme-standards:end branding -->

---

## Overview

### Summary

wyrmctl-namecheap connects the Wyrmctl CLI to Namecheap for DNS discovery, diagnostics, and supported record changes.

### Why This Package

- Adds Namecheap DNS provider discovery to `wyrmctl`
- Lets DNS workflows live beside proxy and certificate desired state
- Keeps provider-specific credentials out of the core CLI package
- Supports operator diagnostics through `wyrmctl dns doctor`
- Persists A, AAAA, CNAME, TXT, MX, SRV, and CAA records through Namecheap `setHosts` during `wyrmctl apply`

### When to Use

Install this provider when your desired-state DNS configuration targets zones managed by Namecheap. Use the core CLI for proxy hosts, TLS certificates, and access lists.

### Features

The provider lists zones and records and exposes DNS capabilities to Wyrmctl. For Namecheap, the XML API writes the full zone host set with setHosts.

### Non-Goals

Continue to use Namecheap tools to provision accounts, create DNS credentials, and manage registrar or hosted-zone settings. This package handles record workflows through Wyrmctl.

---

## Getting Started

### Prerequisites

Use Python 3.10 through 3.14 and a compatible Wyrmctl installation. Live operations require Namecheap API user, key, username, and allow-listed client IP.

### Installation

Install into the same Python environment as Wyrmctl. For an existing pipx installation, run `pipx inject wyrmctl wyrmctl-namecheap`. For uv tools, use `uv tool install --with wyrmctl-namecheap wyrmctl`.

#### uv

<!-- readme-standards:begin installation.uv -->
```bash
uv add wyrmctl-namecheap
```
<!-- readme-standards:end installation.uv -->

#### pip

<!-- readme-standards:begin installation.pip -->
```bash
python -m pip install wyrmctl-namecheap
```
<!-- readme-standards:end installation.pip -->

#### Poetry

<!-- readme-standards:begin installation.poetry -->
```bash
poetry add wyrmctl-namecheap
```
<!-- readme-standards:end installation.poetry -->

### Quick Start

#### Example

<!-- readme-standards:begin example.quick-start -->
Source: [examples/quick_start.py](https://github.com/groupsum/wyrmctl/blob/master/packages/wyrmctl-namecheap/examples/quick_start.py).

```python
from importlib.metadata import entry_points

plugin = next(iter(entry_points(group="wyrmctl.dns_providers", name="namecheap")))
assert plugin.load()().name == plugin.name
print(plugin.name)
```
<!-- readme-standards:end example.quick-start -->

#### Expected Result

The installed entry point loads and prints `namecheap`. It does not need credentials or a network connection.

---

## Usage

### Common Workflows

<!-- readme-standards:begin example.usage -->
Source: [examples/usage.py](https://github.com/groupsum/wyrmctl/blob/master/packages/wyrmctl-namecheap/examples/usage.py).

```python
from wyrmctl_namecheap import NamecheapDnsProvider

provider = NamecheapDnsProvider()
assert "A" in provider.capabilities().record_types
print("A records supported")
```
<!-- readme-standards:end example.usage -->

The example checks the provider’s A-record capability without contacting the API.

Once the provider is installed and configured, `wyrmctl` can validate, plan, apply,
and diagnose Namecheap-backed DNS behavior through the base CLI:

```bash
wyrmctl validate desired-state/dns.yaml
wyrmctl plan desired-state/dns.yaml --owner site-a
wyrmctl apply desired-state/dns.yaml --owner site-a
wyrmctl dns doctor --provider namecheap
wyrmctl dns records --provider namecheap --zone example.com
```

Namecheap apply uses `namecheap.domains.dns.setHosts`, so wyrmctl sends the full
zone host set required by the Namecheap XML API. Unmanaged records returned by
Namecheap are preserved; stale wyrmctl-owned records can be removed with
owner-scoped prune behavior when they are omitted from desired state.
The supported declarative record types are A, AAAA, CNAME, TXT, MX, SRV, and
CAA. MX records require `priority`.

### Configuration

Set the required environment variables:

```bash
export NAMECHEAP_API_USER=your-api-user
export NAMECHEAP_API_KEY=your-api-key
export NAMECHEAP_USERNAME=your-username
export NAMECHEAP_CLIENT_IP=your-public-ip
```

Optional for tests or alternate endpoints:

```bash
export NAMECHEAP_API_BASE_URL=https://api.namecheap.com/xml.response
```

### Error Handling

Use `wyrmctl dns doctor --provider namecheap` to diagnose missing credentials or connectivity. Resolve any plan conflicts or API errors before running apply.

### Best Practices

Keep DNS credentials in environment secrets, review the full owner-scoped plan and replan if live zone records change before apply.

---

## Package Boundary

### What It Owns

The package owns Namecheap request translation, response normalization, and the capabilities exported to the core DNS reconciler.

### Public API and Import Surfaces

`wyrmctl_namecheap.NamecheapDnsProvider` is the Python provider class. The package also exposes client and configuration objects for application integrations.

### Entry Points

<!-- readme-standards:begin entry-points -->
- `wyrmctl.dns_providers` → `namecheap` → `wyrmctl_namecheap.provider:NamecheapDnsProvider`
<!-- readme-standards:end entry-points -->

### Injected Dependencies

The provider accepts a client at construction for testing or integration. Otherwise it creates the Namecheap client lazily using environment configuration.

### Protocol Consumers

Wyrmctl discovers `namecheap` through Python package metadata and consumes its `zones()`, `records(zone)`, and provider capability methods.

### Extensions

Use Wyrmctl’s DNS provider protocol for new providers or inject a test client into this provider to exercise request handling offline.

---

## Operations and Readiness

### Operational Requirements

Run the CLI in an environment that can reach the Namecheap DNS API. Use credentials permitted to read the zone before planning and to change records before applying.

### Health and Observability

Check that `wyrmctl` can discover the provider:

```bash
wyrmctl plugins list
wyrmctl dns doctor --provider namecheap
```

### Security and Resource Limits

Keep API credentials out of desired state and logs. For Namecheap, replan if live zone records change before apply.

### Compatibility

wyrmctl-namecheap supports Python 3.10 through 3.14. The package manifest defines its compatible Wyrmctl versions, and `capabilities()` reports its supported record types.

---

## Verification

### Tests

Run `uv run pytest packages/wyrmctl-namecheap/tests` from the workspace. The suite uses local test doubles for the provider’s API.

### Certification Status

Repository CI tests the Namecheap provider. These checks do not represent separate vendor certification.

### Evidence

The [provider test suite](https://github.com/groupsum/wyrmctl/blob/master/packages/wyrmctl-namecheap/tests/test_namecheap.py) covers request handling and DNS record behavior.

---

## FAQ

### Why

**Why install wyrmctl-namecheap?**

It adds Namecheap DNS capabilities to the installed Wyrmctl CLI.

### How

**How can I confirm that Wyrmctl sees the plugin?**

Run `wyrmctl plugins list` in the environment where both packages are installed and look for `namecheap`.

### When

**When do I need live credentials?**

Supply them before listing or modifying live DNS records. The packaged discovery and capability examples run offline.

---

## Documentation and Related Packages

### More Documentation

- Related PyPI package: https://pypi.org/project/wyrmctl/
- Repository: https://github.com/groupsum/wyrmctl
- Provider docs: https://github.com/groupsum/wyrmctl/tree/master/docs/namecheap.md

### Related Packages

[Wyrmctl](https://pypi.org/project/wyrmctl/) provides the CLI, desired-state contracts, and DNS planning workflow.

### Project Links

<!-- readme-standards:begin project-links -->
- [Documentation](https://github.com/groupsum/wyrmctl/tree/master/packages/wyrmctl-namecheap)
- [Homepage](https://github.com/groupsum/wyrmctl)
- [Issues](https://github.com/groupsum/wyrmctl/issues)
- [Repository](https://github.com/groupsum/wyrmctl)
- [pypi: wyrmctl-namecheap](https://pypi.org/project/wyrmctl-namecheap/)
<!-- readme-standards:end project-links -->

---

## Contributing

### How to Contribute

Submit changes through the Wyrmctl repository and include tests that exercise the relevant Namecheap request or response.

### Development Setup

From the repository root, run `uv sync --all-packages` and `uv run pytest packages/wyrmctl-namecheap/tests`.

### Notes for Maintainers

Refresh managed README blocks with `uv run readme-standards render --all --write` after changing the manifest, entry points, or examples.

---

## Governance

### Ownership and Decision Making

GroupSum’s Wyrmctl maintainers review changes to the Namecheap adapter and its published package.

### Standards and Policies

Follow the [provider contract](https://github.com/groupsum/wyrmctl/blob/master/docs/dns-providers.md) and [repository contributor guidance](https://github.com/groupsum/wyrmctl/blob/master/AGENTS.md) when changing DNS behavior.

### Lifecycle and Migration

The provider is maintained alongside the core CLI. Review the [repository releases](https://github.com/groupsum/wyrmctl/releases) and generate a fresh plan when upgrading wyrmctl-namecheap.

---

## License and Attribution

### License

<!-- readme-standards:begin license -->
Licensed under `Apache-2.0`. See [LICENSE](https://github.com/groupsum/wyrmctl/blob/master/packages/wyrmctl-namecheap/LICENSE).
<!-- readme-standards:end license -->

### Notices

<!-- readme-standards:begin notices -->
No separate NOTICE file is declared. Review the license and bundled third-party attributions.
<!-- readme-standards:end notices -->
