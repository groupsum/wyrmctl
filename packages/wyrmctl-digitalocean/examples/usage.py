from wyrmctl_digitalocean import DigitalOceanDnsProvider

provider = DigitalOceanDnsProvider()
assert "A" in provider.capabilities().record_types
print("A records supported")
