# Student Performance Automation Project

## Overview

Automates analysis and transfer of student performance data using Python. The system processes a CSV file containing student data, classifies grades, maps gender codes, and transmits results to a server via WebSocket. The server receives and stores the processed data.

---

## Table of Contents

- [How to Run](#how-to-run)
- [Language/Libraries Used](#languagelibraries-used)
- [Bonus Features](#bonus-features-implemented)
- [Performance Statistics](#performance-statistics)
- [Known Issues or Limitations](#known-issues-or-limitations)
- [Optimization Notes](#optimization-notes)
- [File Structure](#file-structure)
- [Data Format](#data-format)
- [Grade Classification](#grade-classification)
- [License](#license)
- [Author](#author)

---

## How to Run

### Prerequisites

- Python 3.7+ installed
- Recommended: Create a virtual environment

### Installation & Execution

1. **Clone the repository:**
   ```bash
   git clone https://github.com/Sachin-Kushwaha1/Student-RMS.git
   cd Student-RMS
   ```

2. **Install dependencies:**
   ```bash
   pip install pandas websockets
   ```

3. **Start the server**  
   In a terminal, navigate to `RMS/server` and run:
   ```bash
   python receiver.py
   ```

4. **Run the client**  
   In another terminal, navigate to `RMS/client` and run:
   ```bash
   python main.py
   ```

---

## Language/Libraries Used

- **Language:** Python (100%)
- **Libraries:** pandas, websockets, asyncio, logging, tracemalloc

---

## Bonus Features Implemented

- Handles missing columns gracefully
- Real-time performance statistics (records processed, timing, memory usage)
- Logging and error handling throughout the workflow
- Modular code structure

---

## Performance Statistics

At the end of execution, the client displays:

- Number of records processed
- Time taken to:
  - Load and parse the input file
  - Process records
  - Sort records
  - Transmit data over WebSocket
  - Save the CSV file (server)
- Memory usage (current and peak)
- Bottlenecks/Trade-offs: For large files, sorting and transmission may be slower. Consider chunked streaming for optimization.

---

## Known Issues or Limitations

- For very large datasets, sorting and WebSocket transmission may be slow
- No authentication or encryption for WebSocket connection
- Assumes CSV columns: `StudentID`, `Name`, `Gender`, `GPA` (handles missing columns but expects at least `StudentID` and `GPA`)
- No advanced error reporting to client
- No persistent database; only CSV file output on server
- Single-user mode; no concurrent access support

---

## Optimization Notes

- For small datasets, all operations are fast
- For large datasets, sorting and WebSocket transmission are bottlenecks
- Consider chunked or asynchronous streaming for scalability

---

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

---

## Data Format

- **Student_performance_data.csv** should contain:
  - `StudentID`, `Name`, `Gender` (0=Male, 1=Female), `GPA`

---

## Grade Classification

- `GradeClass` and `GRADE` are computed as:
  - 0: 'A' (GPA ≥ 3.5)
  - 1: 'B' (3.0 ≤ GPA < 3.5)
  - 2: 'C' (2.5 ≤ GPA < 3.0)
  - 3: 'D' (2.0 ≤ GPA < 2.5)
  - 4: 'F' (GPA < 2.0)

---

## License

This project is licensed under the MIT License. See the [LICENSE](LICENSE) file for details.

---

## Author

Sachin Kumar  
[GitHub Profile](https://github.com/Sachin-Kushwaha1)

---

*For questions or support, open an issue on GitHub.*