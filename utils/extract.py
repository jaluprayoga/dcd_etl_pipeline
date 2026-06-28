import requests
from bs4 import BeautifulSoup
import pandas as pd
from datetime import datetime

def extract_data(base_url="https://fashion-studio.dicoding.dev/", total_pages=50):
    products = []
    print("Starting data extraction...")
    
    for page in range(1, total_pages + 1):
        base = base_url.rstrip('/')
        if page == 1:
            url = base_url
        else:
            url = f"{base}/page{page}"
        
        try:
            response = requests.get(url, timeout=10)
            response.raise_for_status()
            
            soup = BeautifulSoup(response.content, 'html.parser')
            
            cards = soup.find_all('div', class_='product-details')
            
            for card in cards:
                title_elem = card.find('h3', class_='product-title')
                title = title_elem.text.strip() if title_elem else None

                price_elem = card.find(class_='price')
                price = price_elem.text.strip() if price_elem else None
        
                rating, colors, size, gender = None, None, None, None
                
                # Extracting details from <p> tags
                p_tags = card.find_all('p')
                for p in p_tags:
                    text = p.text.strip()
                    if "Rating:" in text:
                        rating = text.replace("Rating:", "").strip()
                    elif "Colors" in text:
                        colors = text.strip()
                    elif "Size:" in text:
                        size = text.replace("Size:", "").strip()
                    elif "Gender:" in text:
                        gender = text.replace("Gender:", "").strip()
                
                # Timestamp
                scraped_at = datetime.now().isoformat()
            
                products.append({
                    'Title': title,
                    'Price': price,
                    'Rating': rating,
                    'Colors': colors,
                    'Size': size,
                    'Gender': gender,
                    'Timestamp': scraped_at
                })
                
        except requests.exceptions.RequestException as e:
            print(f"Error while fetching page {page}: {e}")
            continue
        except Exception as e:
            print(f"An error occurred while processing page {page}: {e}")
            continue
            
    print(f"Total extracted products: {len(products)}")
    
    df_raw = pd.DataFrame(products)
    return df_raw

