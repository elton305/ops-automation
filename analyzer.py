import json


def read_good_lines(path):
    good_lines = []
    with open(path) as file:
        for line in file:
            line = line.strip()
            if line == "":
                continue
            parts = line.split("|")
            if len(parts) != 4:
                continue
            good_lines.append(parts)
    return good_lines


def find_failed_jobs(path):
    failed_jobs = []
    previous_message = ""
    for parts in read_good_lines(path):
        job = parts[2].strip()
        message = parts[3].strip()
        if "Job FAILED" in message:
            retry = should_retry(previous_message)
            failed_jobs.append({"job": job, "retry": retry})
        previous_message = message
    return failed_jobs


def should_retry(message):
    message = message.lower()
    if "503" in message:
        return True
    if "timeout" in message:
        return True
    return False


def count_levels(path):
    counts = {"INFO": 0, "WARN": 0, "ERROR": 0}
    for parts in read_good_lines(path):
        level = parts[1].strip()
        counts[level] = counts.get(level, 0) + 1
    return counts


report = {
    "counts": count_levels("logs/sample.log"),
    "failed_jobs": find_failed_jobs("logs/sample.log"),
}

with open("triage_report.json", "w") as file:
    json.dump(report, file, indent=2)
print("Report saved to triage_report.json")
