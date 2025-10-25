#!/usr/bin/env python3
import sys, os

def main():
    if len(sys.argv) < 2:
        print("Usage: analyze_log.py <logfile>")
        sys.exit(1)
    logfile = sys.argv[1]
    out = sys.argv[2] if len(sys.argv) > 2 else "analysis.txt"

    with open(logfile, "r", encoding="utf-8", errors="ignore") as f:
        log = f.read()

    # simple mock analysis
    summary = "This looks like a build failure caused by a test crash (NullPointerException). Try checking your test setup or mock objects."
    result = f"AI Log Analysis Summary:\n\n{summary}\n\nLast 5 log lines:\n" + "\n".join(log.splitlines()[-5:])

    with open(out, "w") as f:
        f.write(result)

    print(result)

if __name__ == "__main__":
    main()
