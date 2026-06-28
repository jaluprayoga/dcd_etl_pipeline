import unittest
from unittest.mock import patch, Mock
import pandas as pd
from utils.extract import extract_data

class TestExtract(unittest.TestCase):
    
    @patch('utils.extract.requests.get')
    def test_extract_data_success(self, mock_get):
        # Make a mock response object with sample HTML content
        mock_response = Mock()
        mock_response.status_code = 200
        mock_response.content = b'''
        <html><body>
            <div class="product-details">
                <h3 class="product-title">T-shirt Mock</h3>
                <div class="price-container"><span class="price">$100.00</span></div>
                <p>Rating: 4.5 / 5</p>
                <p>3 Colors</p>
                <p>Size: L</p>
                <p>Gender: Unisex</p>
            </div>
        </body></html>
        '''
        mock_get.return_value = mock_response

        # Call the extract_data function with total_pages=1
        df = extract_data(total_pages=1)

        # Memeriksa hasil
        self.assertEqual(len(df), 1)
        self.assertEqual(df.iloc[0]['Title'], 'T-shirt Mock')
        self.assertEqual(df.iloc[0]['Price'], '$100.00')
        self.assertEqual(df.iloc[0]['Size'], 'L')