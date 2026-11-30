# wyrmctl-digitalocean

<!-- readme-standards:begin branding -->
<p align="center"><a href="https://github.com/groupsum/wyrmctl"><img src="https://raw.githubusercontent.com/groupsum/wyrmctl/master/docs/images/marketing/npmctl-architecture-infographic.png" alt="Wyrmctl architecture diagram" width="300"></a></p>
<p align="center"><strong>wyrmctl-digitalocean</strong></p>
<p align="center">DigitalOcean DNS provider extension for wyrmctl.</p>
<p align="center">
<a href="https://pypi.org/project/wyrmctl-digitalocean/"><img alt="pypi: wyrmctl-digitalocean" src="https://img.shields.io/pypi/v/wyrmctl-digitalocean?labelColor=1E293B&amp;color=1D4ED8"></a>
<a href="https://github.com/groupsum/wyrmctl/blob/master/packages/wyrmctl-digitalocean/pyproject.toml"><img alt="Source version: 0.4.10" src="https://img.shields.io/static/v1?label=Source%20version&amp;message=0.4.10&amp;labelColor=1E293B&amp;color=4338CA"></a>
<a href="https://github.com/groupsum/wyrmctl/blob/master/packages/wyrmctl-digitalocean/pyproject.toml"><img alt="Python: &gt;=3.10,&lt;3.15" src="https://img.shields.io/static/v1?label=Python&amp;message=%3E%3D3.10%2C%3C3.15&amp;labelColor=1E293B&amp;color=0F766E"></a>
<a href="https://github.com/groupsum/wyrmctl/blob/master/packages/wyrmctl-digitalocean/pyproject.toml"><img alt="Layer: dns-provider" src="https://img.shields.io/static/v1?label=Layer&amp;message=dns-provider&amp;labelColor=1E293B&amp;color=6D28D9"></a>
<a href="https://github.com/groupsum/wyrmctl/blob/master/packages/wyrmctl-digitalocean/README.md#lifecycle-and-migration"><img alt="Lifecycle: active" src="https://img.shields.io/static/v1?label=Lifecycle&amp;message=active&amp;labelColor=1E293B&amp;color=166534"></a>
<a href="https://github.com/groupsum/wyrmctl/blob/master/packages/wyrmctl-digitalocean/LICENSE"><img alt="License: Apache-2.0" src="https://img.shields.io/static/v1?label=License&amp;message=Apache-2.0&amp;labelColor=1E293B&amp;color=86198F"></a>
<a href="https://github.com/groupsum/wyrmctl/blob/master/packages/wyrmctl-digitalocean/README.md#notices"><img alt="Notice: not required" src="https://img.shields.io/static/v1?label=Notice&amp;message=not%20required&amp;labelColor=1E293B&amp;color=475569"></a>
</p>
<p align="center">
<a href="https://pypi.org/project/wyrmctl-digitalocean/"><img alt="Monthly PyPI downloads: wyrmctl-digitalocean" src="https://img.shields.io/pypi/dm/wyrmctl-digitalocean?labelColor=1E293B&amp;color=0E7490"></a>
<a href="https://github.com/groupsum/wyrmctl/blob/master/packages/wyrmctl-digitalocean/README.md"><img alt="README hits: wyrmctl-digitalocean" src="https://hits.sh/github.com/groupsum/wyrmctl/packages/wyrmctl-digitalocean/README.md.svg?label=README%20hits&amp;labelColor=1E293B&amp;color=0E7490"></a>
</p>
<p align="center">
<a href="https://github.com/groupsum/wyrmctl/actions/workflows/ci.yml"><img alt="README standards: CI gate" src="https://img.shields.io/static/v1?label=README%20standards&amp;message=CI%20gate&amp;labelColor=1E293B&amp;color=1D4ED8"></a>
<a href="https://github.com/groupsum/wyrmctl/actions/workflows/ci.yml"><img alt="Tests: repository CI" src="https://img.shields.io/static/v1?label=Tests&amp;message=repository%20CI&amp;labelColor=1E293B&amp;color=0F766E"></a>
<a href="https://github.com/groupsum/wyrmctl/blob/master/packages/wyrmctl-digitalocean/README.md#certification-status"><img alt="Certification: not certified" src="https://img.shields.io/static/v1?label=Certification&amp;message=not%20certified&amp;labelColor=1E293B&amp;color=92400E"></a>
<a href="https://github.com/groupsum/wyrmctl/blob/master/AGENTS.md"><img alt="Governance: repository policy" src="https://img.shields.io/static/v1?label=Governance&amp;message=repository%20policy&amp;labelColor=1E293B&amp;color=4338CA"></a>
<a href="https://github.com/groupsum/wyrmctl/blob/master/packages/wyrmctl-digitalocean/tests/test_digitalocean.py"><img alt="Evidence: test suite" src="https://img.shields.io/static/v1?label=Evidence&amp;message=test%20suite&amp;labelColor=1E293B&amp;color=6D28D9"></a>
</p>
<p align="center"><a href="#overview">Overview</a> · <a href="#installation">Installation</a> · <a href="#quick-start">Quick Start</a> · <a href="#usage">Usage</a> · <a href="#public-api-and-import-surfaces">API</a> · <a href="#contributing">Contributing</a> · <a href="#governance">Governance</a> · <a href="#license">License</a></p>
<!-- readme-standards:end branding -->

---

## Overview

### Summary

wyrmctl-digitalocean connects the Wyrmctl CLI to DigitalOcean for DNS discovery, diagnostics, and supported record changes.

### Why This Package

- Adds DigitalOcean DNS provider discovery to `wyrmctl`
- Lets DNS workflows live beside proxy and certificate desired state
- Keeps DigitalOcean tokens out of the core CLI package
- Supports operator diagnostics through `wyrmctl dns doctor`
- Provides client helpers for DigitalOcean DNS record workflows

### When to Use

Install this provider when your desired-state DNS configuration targets zones managed by DigitalOcean. Use the core CLI for proxy hosts, TLS certificates, and access lists.

### Features

The provider lists zones and records and exposes DNS capabilities to Wyrmctl. For DigitalOcean, domain names identify managed zones.

The provider follows the DigitalOcean Domains and Domain Records API:

- `GET /v2/domains`: discover domains managed in the account.
- `GET /v2/domains/{domain_name}/records`: list DNS records for one domain.
- `POST /v2/domains/{domain_name}/records`: create supported DNS records.
- `PUT /v2/domains/{domain_name}/records/{domain_record_id}`: update a record.
- `DELETE /v2/domains/{domain_name}/records/{domain_record_id}`: delete a record.

```python
from wyrmctl_digitalocean import DigitalOceanClient, DigitalOceanConfig

client = DigitalOceanClient(DigitalOceanConfig.from_env())
record = client.create_record("example.com", type="A", name="www", value="192.0.2.10", ttl=300)
client.update_record("example.com", int(record.record_id), type="A", name="www", value="192.0.2.11", ttl=300)
client.delete_record("example.com", int(record.record_id))
```

CNAME and other supported record types use the same `type`, `name`, `value`,
and `ttl` shape. MX records pass `priority`.

### Non-Goals

Continue to use DigitalOcean tools to provision accounts, create DNS credentials, and manage registrar or hosted-zone settings. This package handles record workflows through Wyrmctl.

---

## Getting Started

### Prerequisites

Use Python 3.10 through 3.14 and a compatible Wyrmctl installation. Live operations require DIGITALOCEAN_API_TOKEN with domain access.

### Installation

Install into the same Python environment as Wyrmctl. For an existing pipx installation, run `pipx inject wyrmctl wyrmctl-digitalocean`. For uv tools, use `uv tool install --with wyrmctl-digitalocean wyrmctl`.

#### uv

<!-- readme-standards:begin installation.uv -->
```bash
uv add wyrmctl-digitalocean
```
<!-- readme-standards:end installation.uv -->

#### pip

<!-- readme-standards:begin installation.pip -->
```bash
python -m pip install wyrmctl-digitalocean
```
<!-- readme-standards:end installation.pip -->

#### Poetry

<!-- readme-standards:begin installation.poetry -->
```bash
poetry add wyrmctl-digitalocean
```
<!-- readme-standards:end installation.poetry -->

### Quick Start

#### Example

<!-- readme-standards:begin example.quick-start -->
Source: [examples/quick_start.py](https://github.com/groupsum/wyrmctl/blob/master/packages/wyrmctl-digitalocean/examples/quick_start.py).

```python
from importlib.metadata import entry_points

plugin = next(iter(entry_points(group="wyrmctl.dns_providers", name="digitalocean")))
assert plugin.load()().name == plugin.name
print(plugin.name)
```
<!-- readme-standards:end example.quick-start -->

#### Expected Result

The installed entry point loads and prints `digitalocean`. It does not need credentials or a network connection.

---

## Usage

### Common Workflows

<!-- readme-standards:begin example.usage -->
Source: [examples/usage.py](https://github.com/groupsum/wyrmctl/blob/master/packages/wyrmctl-digitalocean/examples/usage.py).

```python
from wyrmctl_digitalocean import DigitalOceanDnsProvider

provider = DigitalOceanDnsProvider()
assert "A" in provider.capabilities().record_types
print("A records supported")
```
<!-- readme-standards:end example.usage -->

The example checks the provider’s A-record capability without contacting the API.

Once the provider is installed and configured, `wyrmctl` can validate, plan, apply, or diagnose DigitalOcean-backed DNS behavior through the base CLI:

```bash
wyrmctl validate desired-state/dns.yaml
wyrmctl plan desired-state/dns.yaml --owner site-a
wyrmctl apply desired-state/dns.yaml --owner site-a
wyrmctl dns providers
wyrmctl dns zones --provider digitalocean
wyrmctl dns records --provider digitalocean --zone example.com
```

### Configuration

Set the required environment variable:

```bash
export DIGITALOCEAN_TOKEN=your-digitalocean-token
```

Optional for tests or alternate endpoints:

```bash
export DIGITALOCEAN_API_BASE_URL=https://api.digitalocean.com
```

### Error Handling

Use `wyrmctl dns doctor --provider digitalocean` to diagnose missing credentials or connectivity. Resolve any plan conflicts or API errors before running apply.

### Best Practices

- DigitalOcean record `name` is relative to the zone; use `@` for the root where applicable.
- Keep `DIGITALOCEAN_TOKEN` out of desired-state files and logs.
- Use account and token scoping to avoid mutating foreign-owned DNS.
- Use wyrmctl owner metadata for desired DNS records so apply remains owner-scoped.

---

## Package Boundary

### What It Owns

The package owns DigitalOcean request translation, response normalization, and the capabilities exported to the core DNS reconciler.

### Public API and Import Surfaces

`wyrmctl_digitalocean.DigitalOceanDnsProvider` is the Python provider class. The package also exposes client and configuration objects for application integrations.

### Entry Points

<!-- readme-standards:begin entry-points -->
- `wyrmctl.dns_providers` → `digitalocean` → `wyrmctl_digitalocean.provider:DigitalOceanDnsProvider`
<!-- readme-standards:end entry-points -->

### Injected Dependencies

The provider accepts a client at construction for testing or integration. Otherwise it creates the DigitalOcean client lazily using environment configuration.

### Protocol Consumers

Wyrmctl discovers `digitalocean` through Python package metadata and consumes its `zones()`, `records(zone)`, and provider capability methods.

### Extensions

Use Wyrmctl’s DNS provider protocol for new providers or inject a test client into this provider to exercise request handling offline.

---

## Operations and Readiness

### Operational Requirements

Run the CLI in an environment that can reach the DigitalOcean DNS API. Use credentials permitted to read the zone before planning and to change records before applying.

### Health and Observability

Check that `wyrmctl` can discover the provider:

```bash
wyrmctl plugins list
wyrmctl dns doctor --provider digitalocean
```

### Security and Resource Limits

Keep API credentials out of desired state and logs. For DigitalOcean, review the domain and record ID before applying changes.

### Compatibility

wyrmctl-digitalocean supports Python 3.10 through 3.14. The package manifest defines its compatible Wyrmctl versions, and `capabilities()` reports its supported record types.

---

## Verification

### Tests

Run `uv run pytest packages/wyrmctl-digitalocean/tests` from the workspace. The suite uses local test doubles for the provider’s API.

### Certification Status

Repository CI tests the DigitalOcean provider. These checks do not represent separate vendor certification.

### Evidence

The [provider test suite](https://github.com/groupsum/wyrmctl/blob/master/packages/wyrmctl-digitalocean/tests/test_digitalocean.py) covers request handling and DNS record behavior.

---

## FAQ

### Why

**Why install wyrmctl-digitalocean?**

It adds DigitalOcean DNS capabilities to the installed Wyrmctl CLI.

### How

**How can I confirm that Wyrmctl sees the plugin?**

Run `wyrmctl plugins list` in the environment where both packages are installed and look for `digitalocean`.

### When

**When do I need live credentials?**

Supply them before listing or modifying live DNS records. The packaged discovery and capability examples run offline.

---

## Documentation and Related Packages

### More Documentation

- Related PyPI package: https://pypi.org/project/wyrmctl/
- Repository: https://github.com/groupsum/wyrmctl
- DNS provider docs: https://github.com/groupsum/wyrmctl/tree/master/docs/dns-providers.md

### Related Packages

[Wyrmctl](https://pypi.org/project/wyrmctl/) provides the CLI, desired-state contracts, and DNS planning workflow.

### Project Links

<!-- readme-standards:begin project-links -->
- [Documentation](https://github.com/groupsum/wyrmctl/tree/master/packages/wyrmctl-digitalocean)
- [Homepage](https://github.com/groupsum/wyrmctl)
- [Issues](https://github.com/groupsum/wyrmctl/issues)
- [Repository](https://github.com/groupsum/wyrmctl)
- [pypi: wyrmctl-digitalocean](https://pypi.org/project/wyrmctl-digitalocean/)
<!-- readme-standards:end project-links -->

---

## Contributing

### How to Contribute

Submit changes through the Wyrmctl repository and include tests that exercise the relevant DigitalOcean request or response.

### Development Setup

From the repository root, run `uv sync --all-packages` and `uv run pytest packages/wyrmctl-digitalocean/tests`.

### Notes for Maintainers

Refresh managed README blocks with `uv run readme-standards render --all --write` after changing the manifest, entry points, or examples.

---

## Governance

### Ownership and Decision Making

GroupSum’s Wyrmctl maintainers review changes to the DigitalOcean adapter and its published package.

### Standards and Policies

Follow the [provider contract](https://github.com/groupsum/wyrmctl/blob/master/docs/dns-providers.md) and [repository contributor guidance](https://github.com/groupsum/wyrmctl/blob/master/AGENTS.md) when changing DNS behavior.

### Lifecycle and Migration

The provider is maintained alongside the core CLI. Review the [repository releases](https://github.com/groupsum/wyrmctl/releases) and generate a fresh plan when upgrading wyrmctl-digitalocean.

---

## License and Attribution

### License

<!-- readme-standards:begin license -->
Licensed under `Apache-2.0`. See [LICENSE](https://github.com/groupsum/wyrmctl/blob/master/packages/wyrmctl-digitalocean/LICENSE).
<!-- readme-standards:end license -->

### Notices

<!-- readme-standards:begin notices -->
No separate NOTICE file is declared. Review the license and bundled third-party attributions.
<!-- readme-standards:end notices -->
