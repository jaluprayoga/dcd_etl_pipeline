import unittest
import pandas as pd
from utils.transform import transform_data

class TestTransform(unittest.TestCase):
    
    def setUp(self):
        # mocked df
        self.raw_data = pd.DataFrame([
            {
                'Title': 'Jacket Valid', 'Price': '$10.00', 'Rating': '4.0 / 5',
                'Colors': '2 Colors', 'Size': 'Size: M', 'Gender': 'Gender: Men', 'Timestamp': '2026-03-20'
            },
            {
                'Title': 'Unknown Product', 'Price': '$10.00', 'Rating': 'Invalid Rating / 5',
                'Colors': '1 Colors', 'Size': 'Size: S', 'Gender': 'Gender: Men', 'Timestamp': '2026-03-20'
            },
            {
                'Title': 'Pants Invalid', 'Price': 'Price Unavailable', 'Rating': 'Not Rated',
                'Colors': '2 Colors', 'Size': 'Size: L', 'Gender': 'Gender: Unisex', 'Timestamp': '2026-03-20'
            }
        ])

    def test_transform_data_success(self):
        df_clean = transform_data(self.raw_data)
        
        # Cleaned data should only contain the valid product
        self.assertEqual(len(df_clean), 1)
        self.assertEqual(df_clean.iloc[0]['Title'], 'Jacket Valid')
        self.assertEqual(df_clean.iloc[0]['Price'], 160000.0)
        self.assertEqual(df_clean.iloc[0]['Rating'], 4.0)
        self.assertEqual(df_clean.iloc[0]['Colors'], 2)
        self.assertEqual(df_clean.iloc[0]['Size'], 'M')
        self.assertEqual(df_clean.iloc[0]['Gender'], 'Men')

        