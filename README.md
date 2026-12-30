# SHA-256 File Integrity Checker

## About
A beginner-friendly cybersecurity project
that calculates SHA-256 hashes of files
to detect unauthorized modifications.

## Features
- Calculates SHA-256 file hashes.
- Reads files in binary mode.
- Processes files in 4096-byte chunks.
- Detects modified files.
- Identifies new and deleted files.
- Handles missing and unreadable files.

## Technologies Used
- Python
- hashlib
- os

## How to Run

1. Clone this repository.
2. Open the project folder.
3. Run:

   python hash_checker.py

4. Modify a file inside test_folder.
5. Run the comparison and observe the results.

## Legal and Ethical Note

Scanning or attacking systems you do not
own or have written permission to test is
illegal. This tool only monitors your own
test folder.

## Why SHA-256?

SHA-256 produces a 256-bit hash value.
Even a tiny change in file content produces
a significantly different hash.

SHA-256 is preferred over SHA-1 because
SHA-1 has known collision vulnerabilities.
