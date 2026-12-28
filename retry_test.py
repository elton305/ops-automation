import requests
import time 

def call_with_retry(url):
    success = False
    for attempt in range(1,4):
        response = requests.get(url)
        print("Attempt", attempt, "got", response.status_code)
        if response.status_code == 200:
            success = True
            break
        if attempt < 3:
            wait = 2 ** (attempt -1)
            print ("Waiting", wait, "seconds")
            time.sleep(wait)
    return success

worked = call_with_retry("https://httpbin.org/status/200")

if worked:
    print("It worked, no human needed")
else:
    print("Failed after 3 tries, calling a human")

