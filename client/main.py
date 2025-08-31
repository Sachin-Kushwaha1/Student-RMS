
import logging
import pandas as pd
import time
import tracemalloc
import asyncio
import websockets

CSV_FILE = 'Student_performance_data.csv'
SERVER_URI = 'ws://localhost:8765'

def clean_data(df):
    expected_cols = ['StudentID', 'Name', 'Gender', 'GPA']
    present_cols = [col for col in expected_cols if col in df.columns]
    missing_cols = [col for col in expected_cols if col not in df.columns]
    if missing_cols:
        logging.warning(f"Missing columns in CSV: {missing_cols}. Proceeding with available columns: {present_cols}")
    df = df[present_cols]
    # Map Gender codes: 0 -> Male, 1 -> Female
    if 'Gender' in df.columns:
        df['Gender'] = df['Gender'].map({0: 'Male', 1: 'Female', '0': 'Male', '1': 'Female'})
    # GradeClass: 0: 'A' (GPA >= 3.5), 1: 'B' (3.0 <= GPA < 3.5), 2: 'C' (2.5 <= GPA < 3.0), 3: 'D' (2.0 <= GPA < 2.5), 4: 'F' (GPA < 2.0)
    def grade_class(gpa):
        if gpa >= 3.5:
            return 0
        elif gpa >= 3.0:
            return 1
        elif gpa >= 2.5:
            return 2
        elif gpa >= 2.0:
            return 3
        else:
            return 4
    def grade_label(cls):
        return {0: 'A', 1: 'B', 2: 'C', 3: 'D', 4: 'F'}.get(cls, 'F')
    if 'GPA' in df.columns:
        df['GradeClass'] = df['GPA'].apply(grade_class)
        df['GRADE'] = df['GradeClass'].apply(grade_label)
    return df

def list_students(df):
    print(df)

def search_student(df, student_id):
    result = df[df['StudentID'] == student_id]
    print(result)

def sort_students(df, by='GPA'):
    sorted_df = df.sort_values(by=by, ascending=False)
    print(sorted_df)
    return sorted_df

async def send_csv(df):
    try:
        async with websockets.connect(SERVER_URI) as ws:
            csv_data = df.to_csv(index=False)
            await ws.send(csv_data)
            print("Data sent to server.")
    except Exception as e:
        logging.error(f"WebSocket error: {e}")

def main():
    logging.basicConfig(level=logging.INFO, format='%(asctime)s %(levelname)s %(message)s')
    tracemalloc.start()
    metrics = {}
    try:
        # Load and parse input file
        t0 = time.time()
        df = pd.read_csv(CSV_FILE)
        t1 = time.time()
        metrics['load_time'] = t1 - t0
        metrics['num_records'] = len(df)
        # Clean and process data
        t2 = time.time()
        df_clean = clean_data(df)
        t3 = time.time()
        metrics['process_time'] = t3 - t2
        # Sort records
        t4 = time.time()
        df_sorted = sort_students(df_clean)
        t5 = time.time()
        metrics['sort_time'] = t5 - t4
        # Transmit data over WebSocket
        async def transmit():
            t6 = time.time()
            await send_csv(df_sorted)
            t7 = time.time()
            return t7 - t6
        metrics['transmit_time'] = asyncio.run(transmit())
        # Memory usage
        current, peak = tracemalloc.get_traced_memory()
        metrics['memory_current_kb'] = current / 1024
        metrics['memory_peak_kb'] = peak / 1024
        tracemalloc.stop()
        # Print metrics
        print("\n--- Performance Metrics ---")
        print(f"Number of records processed: {metrics['num_records']}")
        print(f"Time taken to load and parse input file: {metrics['load_time']:.4f} seconds")
        print(f"Time taken to process records: {metrics['process_time']:.4f} seconds")
        print(f"Time taken to sort records: {metrics['sort_time']:.4f} seconds")
        print(f"Time taken to transmit data over WebSocket: {metrics['transmit_time']:.4f} seconds")
        print(f"Current memory usage: {metrics['memory_current_kb']:.2f} KB; Peak: {metrics['memory_peak_kb']:.2f} KB")
        print("--- End of Metrics ---\n")
        # Bottlenecks/Trade-offs
        print("Performance bottlenecks: For large files, sorting and WebSocket transmission may be slower. Consider chunked streaming for optimization.")
    except Exception as e:
        logging.error(f"Error: {e}")

if __name__ == "__main__":
    main()
