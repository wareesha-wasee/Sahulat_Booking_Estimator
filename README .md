# Sahulat Booking Cost Estimator (Python Tool Track)

A command-line cost estimator built for the Sahulat super app (FemHack 2026 - AI&DS Basic Track). It reads official PKR price ranges from `services.csv`, calculates average estimated costs and 20% late-cancellation fees, and stores all booking records in `bookings_output.csv`.

## How to Run
1. Ensure `sahulat_estimator.py` and `services.csv` are in the same folder.
2. Run in terminal: `python sahulat_estimator.py`
3. Choose options `1` to `4` from the menu.

Choose from the interactive menu (1 New Booking, 2 View Bookings, 3 Cancel Booking, 4 Exit).Test Cases & ValidationTest CaseInput ProvidedExpected OutputActual OutputStatusNormal CaseName: sara, ID: S013Calculates avg cost (Rs. 4,250) & 20% fee (Rs. 850), saves to CSVSaved accurately in bookings_output.csvPassInvalid InputService ID: 5013Rejects unknown ID safely without crashing"Error: Invalid Service ID..." shownPassEdge CaseEmpty Name ("")Blocks blank customer booking"Error: Customer name cannot be empty."PassFiles Includedsahulat_estimator.py — Main Python applicationservices.csv — Official service rates datasetbookings_output.csv — Generated booking records and cancellation feesflowchart — Program execution flowchartSahulat_Presentation — Project presentation slidesAI Tool DeclarationGemini AI was used to assist with Python code structuring, flowchart generation, and documentation; all code was executed, tested, and verified by the author.
