# ops-automation

A small Python helper that reads computer job logs and finds what went wrong.

## What it does

- Reads a log file, one line at a time
- Skips blank or broken lines
- Counts the INFO, WARN and ERROR lines
- Finds every job that failed
- Works out why each job failed, and whether it's safe to try again (like a busy server) or needs a human (like a missing permission)
- Saves everything in a report file called `triage_report.json`

## How to run it

```
python analyzer.py
```

## What the report looks like

```json
{
  "counts": {"INFO": 15, "WARN": 3, "ERROR": 7},
  "failed_jobs": [
    {"job": "CUSTOMER_FEED_S3", "retry": false},
    {"job": "FX_RATES_LOAD", "retry": true}
  ]
}
```

## What's next

Teaching it to fix simple problems by itself, with an AI helper deciding what to do.