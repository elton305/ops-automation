# ops-automation

A small Python triage agent that reads job scheduler logs, finds failed jobs, and decides whether to retry them or call a human.

## What it does

- Reads a log file and skips blank or broken lines
- Counts the INFO, WARN and ERROR lines
- Finds every failed job and looks at the line before the failure for the reason
- Marks temporary problems (503, timeout) as safe to retry
- Retries those up to 3 times, waiting 1 then 2 seconds between tries
- Calls a human if a job isn't safe to retry, or still fails after 3 tries
- Saves a report to `triage_report.json`

"Calling a human" is currently a message on screen.

## How to run it

```
pip install requests
python analyzer.py
```

## Example report

```json
{
  "counts": {"INFO": 15, "WARN": 3, "ERROR": 7},
  "failed_jobs": [
    {"job": "CUSTOMER_FEED_S3", "retry": false},
    {"job": "FX_RATES_LOAD", "retry": true}
  ]
}
```

## Current limits

- The retry decision uses simple keyword rules.
- Job reruns are simulated with a practice web address (httpbin.org), not a real scheduler.
- The failure reason is assumed to be on the line just before `Job FAILED`.

## What's next

Using an AI model to judge errors the rules don't recognise.
The tickets this agent raises can be sent to [hello-mule](https://github.com/elton305/hello-mule), a small MuleSoft app that receives and routes them.