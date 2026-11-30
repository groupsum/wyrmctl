from wyrmctl_namecheap import NamecheapDnsProvider

provider = NamecheapDnsProvider()
assert "A" in provider.capabilities().record_types
print("A records supported")
