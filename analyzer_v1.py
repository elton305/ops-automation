def should_retry(message):
    message = message.lower()
    if "503" in message:
        return True
    if "timeout" in message:
        return True
    return False

error_count = 0
info_count = 0
warn_count = 0

with open("logs/sample.log") as file:
    for line in file:
        line = line.strip()
        if line == "":
            continue
        parts = line.split("|")
        if len(parts) != 4:
            continue
        level = parts[1].strip()
        if level == "WARN":
            warn_count = warn_count + 1
        elif level == "INFO":
            info_count = info_count + 1
        elif level == "ERROR":
            error_count = error_count + 1
            job = parts[2].strip()
            message = parts[3].strip()
            print (job, "-", message, "-retry", should_retry(message))

    print("ERROR", error_count)
    print("INFO", info_count)
    print("WARN", warn_count)