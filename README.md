# Heartbeat Monitoring System

This project implements a simple heartbeat monitoring system that processes events from a JSON file, detects missed heartbeats for each service, and triggers alerts when 3 consecutive heartbeats are missed.

## Setup
- Requires Python 3.6+ (uses standard library only—no external dependencies).
- Place the input file (`events-merito.json`) in the same directory as `main.py`.

## Run the Main Solution
To process the events and print the alerts:

Python main.py

## Run the Test Cases
To run the included unit tests (covering alert triggering, near-miss, unordered input, and malformed events):

python -m unittest test_heartbeat.py

## Notes
- The system skips malformed events (e.g., missing fields or invalid timestamps) without crashing.
- Alerts are triggered only for confirmed gaps between received heartbeats (no alerts for potential trailing misses at the end of the data).
- Code prioritizes readability, simplicity, and edge-case handling as per the assignment guidelines.


