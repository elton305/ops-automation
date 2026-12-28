from retry_helper import should_retry

assert should_retry("HTTP 503 Service Unavailable") == True
assert should_retry("Timeout after 30000ms") == True
assert should_retry("AccessDenied: s3:PutObject") == False

print("All tests passed")