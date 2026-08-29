# Simple Port Scanner

A beginner Python project that scans a target host to check which TCP ports are open, using multithreading for speed.

Built while learning Python fundamentals: variables, input handling, string parsing, lists, loops, error handling, file I/O, and concurrency.

**⚠️ Only scan hosts you own or have explicit permission to scan** (e.g. `127.0.0.1`, your own home network, or a legal practice target like scanme.nmap.org). Scanning systems without authorization is illegal in most jurisdictions.

## How it works

The scanner attempts a TCP connection to each port on the target. If the connection succeeds, the port is reported as open; if not, it's closed. Multiple ports are checked simultaneously using a thread pool, which makes scanning much faster than checking one port at a time.

## Features

- Takes target IP and port(s) as user input
- Accepts multiple ports as a comma-separated list (e.g. `22,80,443`)
- Custom timeout, also set via user input
- Gracefully handles invalid input (non-numeric ports/timeouts) instead of crashing
- Scans ports concurrently using `ThreadPoolExecutor`
- Saves results to a timestamped `.txt` file for each scan
- Prints a summary of open/closed ports at the end

## Requirements

- Python 3.10+
- No third-party packages — uses only the standard library (`socket`, `concurrent.futures`, `datetime`)

## Usage

```bash
python simple_port_scanner.py
```

You'll be prompted for:
1. A target IP (e.g. `127.0.0.1`)
2. Ports to check, comma-separated (e.g. `21,22,80,443,8000`)
3. A timeout in seconds (e.g. `0.5`)

Results print to the terminal and are also saved to a file named like `scan_127.0.0.1_20260829_152041.txt`.

## What I learned

This project was my first real dive back into Python after a while, and my starting point for building supercurricular experience toward cybersecurity. Key concepts covered:

- Reading and validating user input
- Parsing strings into lists (`.split()`)
- Type conversion and error handling (`try`/`except`)
- Writing to files with `open()`
- Formatting dates with `strftime`
- Concurrency with `ThreadPoolExecutor` and why it speeds up I/O-bound tasks like network scanning

## Possible future improvements

- Banner grabbing to identify running services
- Export results as JSON/CSV
- Command-line arguments instead of interactive prompts
- UDP scanning support
