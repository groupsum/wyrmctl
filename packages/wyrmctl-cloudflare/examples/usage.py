from wyrmctl_cloudflare import CloudflareDnsProvider

provider = CloudflareDnsProvider()
assert "A" in provider.capabilities().record_types
print("A records supported")
