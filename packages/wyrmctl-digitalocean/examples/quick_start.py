from importlib.metadata import entry_points

plugin = next(iter(entry_points(group="wyrmctl.dns_providers", name="digitalocean")))
assert plugin.load()().name == plugin.name
print(plugin.name)
