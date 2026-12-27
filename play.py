counts = {}

print(counts.get("INFO", 0))
print(counts.get("DEBUG", 0))

counts["DEBUG"] = counts.get("DEBUG", 0) + 1
print(counts)