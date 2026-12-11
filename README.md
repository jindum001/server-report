# Server Report

A beginner python project that reads a server inventory from 'servers.json' and prints a short report on the health and the tagging of the server fleet.


## What It Does

1. Loads 'servers.json' and shows a clear message if the file is missing.
2. Counts running and stopped servers.
3. Lists servers with no 'owner' tag.
4. Flags servers using 80%+ CPU or more.
5. Saves the flagged servers to 'report.csv'.

## How to run
''' bash
python3 inventory.py
