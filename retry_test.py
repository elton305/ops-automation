import requests
import time 


success = False

for attempt in range(1,4):
    response = requests.get("https://httpbin.org/status/503")
    print("Attempt", attempt, "got", response.status_code)
    if response.status_code == 200:
        success = True
        break
    time.sleep(2)

if success:
    print("It worked, no human needed")
else:
    print("Failed after 3 tries, calling a human")