from wyrmctl_godaddy import GoDaddyDnsProvider

provider = GoDaddyDnsProvider()
assert "A" in provider.capabilities().record_types
print("A records supported")
