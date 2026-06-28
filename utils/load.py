import pandas as pd
import json
import os
from pathlib import Path
from sqlalchemy import create_engine, text
from google.oauth2.service_account import Credentials
from googleapiclient.discovery import build
from dotenv import load_dotenv

# Load environment variables
BASE_DIR = Path(__file__).resolve().parent.parent
load_dotenv(dotenv_path=BASE_DIR / ".env")

# Set PostgreSQL
DB_URI = os.getenv('DB_URI', '')
TABLE_NAME = os.getenv('TABLE_NAME', 'cleaned_products')

# Set Google Sheets
SERVICE_ACCOUNT_FILE = os.getenv('SERVICE_ACCOUNT_FILE', 'google-sheets-api.json') 
SPREADSHEET_ID = os.getenv('SPREADSHEET_ID', '')
SHEET_RANGE = os.getenv('SHEET_RANGE', 'Sheet1!A1') 
CSV_FILENAME = os.getenv('CSV_FILENAME', 'products.csv')


def _load_to_csv(df, filename):

    try:
        print(f"-> Saving to CSV...")
        df.to_csv(filename, index=False) 

        print("Successfully saved to CSV.")
    except Exception as e:
        print(f"Failed to save to CSV: {e}")

def _load_to_postgres(df, uri, table):

    try:
        print(f"-> Saving to PostgreSQL/Supabase...")
        engine = create_engine(uri)

        # Delete existing data in the table before inserting new data
        with engine.begin() as connection:
            try:
                connection.execute(text(f'TRUNCATE TABLE {table}'))
            except Exception:
                pass
        
        # Save the DataFrame to PostgreSQL/Supabase
        df.to_sql(table, engine, if_exists='append', index=False)
        print(f"Successfully saved to PostgreSQL/Supabase: {table}")
        
        # Close the connection
        engine.dispose()
    except Exception as e:
        print(f"Failed to save to PostgreSQL/Supabase: {e}")

def _load_to_google_sheets(df, json_file, spreadsheet_id, sheet_range):

    try:
        print(f"-> Saving to Google Sheets...")
        
        # Validate credential file
        if not os.path.exists(json_file):
            print(f"Credential file {json_file} not found.")
            return

        SCOPES = ['https://www.googleapis.com/auth/spreadsheets']
        creds = Credentials.from_service_account_file(json_file, scopes=SCOPES)
        service = build('sheets', 'v4', credentials=creds)

        df_sheets = df.copy()

        # Convert Timestamp to string to avoid issues with Google Sheets
        if 'Timestamp' in df_sheets.columns:
            df_sheets['Timestamp'] = df_sheets['Timestamp'].astype(str)
        
        # Add header in the first row
        data_to_write = [df_sheets.columns.tolist()] + df_sheets.values.tolist()
        body = {
            'values': data_to_write
        }

        # Clear existing data before writing new data
        service.spreadsheets().values().clear(
            spreadsheetId=spreadsheet_id, range=sheet_range, body={}
        ).execute()

        result = service.spreadsheets().values().update(
            spreadsheetId=spreadsheet_id,
            range=sheet_range,
            valueInputOption='USER_ENTERED',
            body=body
        ).execute()
        
        print(f"Successfully saved to Google Sheets.")

    except Exception as e:
        print(f"Failed to save to Google Sheets: {e}")


def load_data(df):

    if df is None or df.empty:
        print("Dataframe is empty.")
        return

    print("Starting data loading process...")
    
    _load_to_csv(df, CSV_FILENAME)
    _load_to_postgres(df, DB_URI, TABLE_NAME)
    _load_to_google_sheets(df, SERVICE_ACCOUNT_FILE, SPREADSHEET_ID, SHEET_RANGE)
    
    print("Data loading process completed.")
