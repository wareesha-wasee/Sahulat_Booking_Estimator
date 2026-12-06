 # Sahulat Booking Cost Estimator

**Track:** Python Tool Track — FemHack 2026 (AI&DS Basic, Batch 16)

## Project Overview
An interactive command-line tool built in Python for the Sahulat super app. It reads official service categories and PKR price ranges from `services.csv`, calculates estimated average costs and 20% late-cancellation fees, validates user inputs, and stores persistent booking records in `bookings_output.csv`.

## Key Features
- **Official Rate Lookup:** Reads 17 Sahulat services and PKR price ranges from `services.csv`.
- **Cost & Cancellation Fee Calculation:** Automatically computes Estimated Average Cost `(Min + Max) / 2` and the **20% Late Cancellation Fee**.
- **Persistent CSV Storage:** Saves new bookings and updates cancelled statuses inside `bookings_output.csv`.
- **Defensive Error Handling:** Safely handles missing CSV files, blank customer names, and invalid Service/Booking IDs without crashing.

## How to Run
1. Ensure `sahulat_estimator.py` and `services.csv` are in the same folder.
2. Open your terminal and run:
   ```bash
   python sahulat_estimator.py

 
