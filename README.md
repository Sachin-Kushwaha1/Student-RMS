# Student Performance Automation Project

## Overview

Automates analysis and transfer of student performance data using Python. Processes a CSV file, classifies grades, maps gender codes, and transmits results to a server via WebSocket. The server receives and saves the processed data.

## Features

- Loads and cleans student data from CSV
- Maps gender codes (0/1) to Male/Female
- Classifies grades using GPA into GradeClass (0-4) and GRADE (A-F)
- Core operations: list, search, sort
- Sends processed data over WebSocket
- Server receives and saves CSV data
- Logs and prints performance metrics

## File Structure

```
RMS/
  client/
    main.py
    Student_performance_data.csv
  server/
    receiver.py
    received_data.csv
```

## How to Run

1. **Start the server**
   - Open a terminal in `RMS/server` and run:
     ```
     python receiver.py
     ```
2. **Run the client**
   - Open a terminal in `RMS/client` and run:
     ```
     python main.py
     ```

## Language/Libraries Used

- **Language:** Python 3.7+
- **Libraries:** pandas, websockets, asyncio, logging, tracemalloc

Install dependencies with:

```
pip install pandas websockets
```

## Data Format

- **Student_performance_data.csv** should contain columns:
  - `StudentID`, `Name`, `Gender` (0=Male, 1=Female), `GPA`

## Grade Classification

- `GradeClass` and `GRADE` are computed as:
  - 0: 'A' (GPA >= 3.5)
  - 1: 'B' (3.0 <= GPA < 3.5)
  - 2: 'C' (2.5 <= GPA < 3.0)
  - 3: 'D' (2.0 <= GPA < 2.5)
  - 4: 'F' (GPA < 2.0)

## Bonus Features Implemented

- Handles missing columns gracefully
- Real-time performance statistics
- Logging and error handling
- Modular code structure (in previous versions)

## Performance Statistics

At the end of execution, the following metrics are displayed:

- Number of records processed
- Time taken to:
  - Load and parse the input file
  - Process records
  - Sort records
  - Transmit data over WebSocket
  - Save the CSV file (server)
- Memory usage (current and peak)
- Bottlenecks: For large files, sorting and transmission may be slower. Consider chunked streaming for optimization.

## Known Issues or Limitations

- For very large datasets, sorting and WebSocket transmission may be slow.
- No authentication or encryption on WebSocket connection.
- Assumes CSV columns: `StudentID`, `Name`, `Gender`, `GPA` (handles missing columns but expects at least `StudentID` and `GPA`).
- No advanced error reporting to client.
- No persistent database; only CSV file output.

## Optimization Notes

- For small datasets, all operations are fast.
- For large datasets, sorting and WebSocket transmission may be bottlenecks.
- Consider chunked or asynchronous streaming for scalability.

## Author

Sachin Kumar
