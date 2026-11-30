from wyrmctl_route53 import Route53DnsProvider

provider = Route53DnsProvider()
assert "A" in provider.capabilities().record_types
print("A records supported")
