def find_failed_jobs(path):
    failed_jobs = []
    with open(path) as file:
        for line in file:
            line = line.strip()
            if line == "":
                continue
            parts = line.split("|")
            if len(parts) != 4:
                continue
            job = parts[2].strip()
            message = parts[3].strip()
            if "Job FAILED" in message:
                failed_jobs.append(job)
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
    with open(path) as file:
        for line in file:
            line = line.strip()
            if line == "":
                continue
            parts = line.split("|")
            if len(parts) != 4:
                continue
            level = parts[1].strip()
            counts[level] = counts.get(level, 0) + 1
        return counts


result = count_levels("logs/sample.log")
print(result)
failed = find_failed_jobs("logs/sample.log")
print(failed)