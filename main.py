from utils.extract import extract_data
from utils.transform import transform_data
from utils.load import load_data

subset= ['Title', 'Price', 'Rating', 'Colors', 'Size', 'Gender']

def run_pipeline():
     # Extract
    print("\n[EXTRACT]")
    raw_data = extract_data()
    if raw_data is None or raw_data.empty:
        print("Extraction process failed.")
        return
    
    subset_raw_data = raw_data[subset]
    
    print(f"Duplicate raw data : {subset_raw_data.duplicated().sum()}")
    print(f"Unique raw data:\n {subset_raw_data.nunique()}")

    # Transform
    print("\n[TRANSFORM]")
    clean_data = transform_data(raw_data)
    if clean_data is None or clean_data.empty:
        print("Transformation process failed.")
        return
    
    subset_clean_data = clean_data[subset]

    print(f"Duplicate clean data : {subset_clean_data.duplicated().sum()}")
    print(f"Unique clean data:\n {subset_clean_data.nunique()}")
    print(clean_data.sample(5))
    print(clean_data.info())
    
    
    # Load
    print("\n[LOAD]")
    load_data(clean_data)

if __name__ == "__main__":
    run_pipeline()