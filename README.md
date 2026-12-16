# python-port-scanner
Multithreaded TCP port scanner in Python that detects open ports and their services
# Python Port Scanner

A simple multithreaded TCP port scanner written in Python. It checks which ports are open on a target host and shows the common service name for each one.

> For educational use on systems you own or have permission to test.

## How it works
- `scan()` opens a TCP socket and calls `connect_ex()`. A result of `0` means the port is open.
- A 0.5 second timeout keeps closed or filtered ports from blocking the scan.
- Each port is scanned in its own thread (`threading`), so the whole range finishes in seconds instead of minutes.
- `service_name()` uses `socket.getservbyport()` to look up the known service (for example 80 is http, 445 is microsoft-ds).
- `join()` waits for all threads before printing `scan finished`.

## Usage
```
python ipscanner.py
```
Change `host` and the port range (`range(1, 1000)`) in the code.

## Example output
```
port 135 open - service: epmap
port 445 open - service: microsoft-ds
scan finished
```

## Roadmap
- Command-line arguments with argparse
- Banner grabbing
- Save results to a file

## Requirements
Python 3, standard library only.
