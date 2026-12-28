import json

report = {"INFO": 15, "WARN": 3, "ERROR": 7}

print(report)
print(json.dumps(report, indent=2))
with open("report.json", "w") as file:
    json.dump(report, file, indent=2)