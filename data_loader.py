import pandas as pd
import csv

def load_csv_safely(file_path: str) -> pd.DataFrame:
    """
    Loads a CSV or TSV file robustly by first detecting its dialect (separator, etc.).
    """
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            # Use the Sniffer to automatically detect the separator (comma, tab, etc.)
            dialect = csv.Sniffer().sniff(f.read(1024))
            f.seek(0) # Go back to the start of the file
            
            # Now, read the file with pandas using the detected separator
            #print(f"INFO: Detected CSV separator as '{dialect.delimiter}'")
            df = pd.read_csv(file_path, dialect=dialect)
            return df

    except Exception as e:
        print(f"ERROR: Could not load or parse the CSV file at {file_path}. Error: {e}")
        return None # type: ignore
