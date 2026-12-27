# ops-automation

A small Python helper that reads computer job logs and finds what went wrong.

## What it does

- Reads a log file, one line at a time
- Skips blank or broken lines
- Counts the INFO, WARN and ERROR lines
- Has a helper that decides which errors are safe to try again (like a busy server) and which need a human (like a missing permission)

## How to run it

```
python analyzer.py
```

## What's next

Teaching it to fix simple problems by itself, with an AI helper deciding what to do.
