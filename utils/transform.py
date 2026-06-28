import pandas as pd

def transform_data(df):
    print("Memulai proses transformasi data...")
    
    try:
        df_clean = df.copy()
        df_clean = df_clean.dropna()
        df_clean = df_clean.drop_duplicates(subset=['Title', 'Price', 'Rating', 'Colors', 'Size', 'Gender'], keep='first')
        
        # Filter data invalid
        df_clean = df_clean[~df_clean['Title'].astype(str).str.contains("Unknown Product", case=False, na=False)]
        df_clean = df_clean[~df_clean['Rating'].astype(str).str.contains("Invalid Rating|Not Rated", case=False, na=False)]
        df_clean = df_clean[~df_clean['Price'].astype(str).str.contains("Unavailable|None", case=False, na=False)]
        
        df_clean['Price'] = df_clean['Price'].astype(str).str.replace('$', '', regex=False)
        df_clean['Price'] = pd.to_numeric(df_clean['Price'], errors='coerce') * 16000.0
        
        df_clean['Rating'] = df_clean['Rating'].astype(str).str.extract(r'(\d+\.\d+)')[0]
        df_clean['Rating'] = pd.to_numeric(df_clean['Rating'], errors='coerce')
        
        df_clean['Colors'] = df_clean['Colors'].astype(str).str.extract(r'(\d+)')[0]
        df_clean['Colors'] = pd.to_numeric(df_clean['Colors'], errors='coerce')
        
        df_clean['Size'] = df_clean['Size'].astype(str).str.replace('Size: ', '', regex=False).str.strip()
        df_clean['Gender'] = df_clean['Gender'].astype(str).str.replace('Gender: ', '', regex=False).str.strip()
        
        df_clean['Timestamp'] = pd.to_datetime(df_clean['Timestamp'], errors='coerce')

        df_clean = df_clean.dropna()
        
        dtypes_dict = {
            'Title': 'object',
            'Price': 'float64',
            'Rating': 'float64',
            'Colors': 'int64',
            'Size': 'object',
            'Gender': 'object',
            'Timestamp': 'datetime64[ns]'
        }
        
        dtypes_dict = {kolom: dtype for kolom, dtype in dtypes_dict.items() if kolom in df_clean.columns}
        df_clean = df_clean.astype(dtypes_dict)
        df_clean = df_clean.reset_index(drop=True)
        
        return df_clean
        
    except Exception as e:
        print(f"Terjadi kesalahan saat proses transformasi: {e}")
        return None
