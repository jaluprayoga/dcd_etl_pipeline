
import unittest
from unittest.mock import patch, MagicMock
import pandas as pd
import os
from utils.load import _load_to_csv, _load_to_postgres, _load_to_google_sheets, load_data

class TestLoad(unittest.TestCase):

    def setUp(self):
        # mocked df
        self.df = pd.DataFrame({
            'Title': ['Baju Test'], 'Price': [160000.0], 'Rating': [4.5],
            'Colors': [2], 'Size': ['M'], 'Gender': ['Men'], 'Timestamp': ['2026-03-20']
        })

    # CSV Test
    @patch('utils.load.pd.DataFrame.to_csv')
    def test_load_to_csv_success(self, mock_to_csv):
        _load_to_csv(self.df, 'dummy.csv')
        mock_to_csv.assert_called_once()

    @patch('utils.load.pd.DataFrame.to_csv', side_effect=Exception("Disk full"))
    def test_load_to_csv_error(self, mock_to_csv):
        _load_to_csv(self.df, 'dummy.csv')
        mock_to_csv.assert_called_once()


    # POSTGRES TEST
    @patch('utils.load.create_engine')
    @patch('utils.load.pd.DataFrame.to_sql')
    def test_load_to_postgres_success(self, mock_to_sql, mock_create_engine):
        mock_engine = MagicMock()
        mock_create_engine.return_value = mock_engine
        
        _load_to_postgres(self.df, 'sqlite:///:memory:', 'dummy_table')
        
        mock_create_engine.assert_called_once()
        mock_to_sql.assert_called_once()

    @patch('utils.load.create_engine', side_effect=Exception("Connection failed"))
    def test_load_to_postgres_error(self, mock_create_engine):
        # force error to test exception handling
        _load_to_postgres(self.df, 'sqlite:///:memory:', 'dummy_table')
        mock_create_engine.assert_called_once()


    # GOOGLE SHEETS TEST
    @patch('utils.load.os.path.exists')
    @patch('utils.load.build')
    @patch('utils.load.Credentials.from_service_account_file')
    def test_load_to_google_sheets_success(self, mock_creds, mock_build, mock_exists):
        mock_exists.return_value = True # JSON file simulated to exist
        mock_service = MagicMock()
        mock_build.return_value = mock_service
        
        _load_to_google_sheets(self.df, 'dummy.json', 'dummy_id', 'Sheet1!A1')
        
        mock_exists.assert_called_once()
        mock_creds.assert_called_once()
        mock_build.assert_called_once()

    @patch('utils.load.os.path.exists')
    def test_load_to_google_sheets_file_not_found(self, mock_exists):
        mock_exists.return_value = False # Simulate missing JSON file
        _load_to_google_sheets(self.df, 'missing.json', 'dummy_id', 'Sheet1!A1')
        mock_exists.assert_called_once()

    @patch('utils.load.os.path.exists')
    @patch('utils.load.Credentials.from_service_account_file', side_effect=Exception("Invalid credentials"))
    def test_load_to_google_sheets_error(self, mock_creds, mock_exists):
        mock_exists.return_value = True
        # force error when reading credentials to enter the except block
        _load_to_google_sheets(self.df, 'dummy.json', 'dummy_id', 'Sheet1!A1')
        mock_creds.assert_called_once()


    @patch('utils.load._load_to_csv')
    @patch('utils.load._load_to_postgres')
    @patch('utils.load._load_to_google_sheets')
    def test_load_data_success(self, mock_gs, mock_pg, mock_csv):
        load_data(self.df)
        mock_csv.assert_called_once()
        mock_pg.assert_called_once()
        mock_gs.assert_called_once()

    def test_load_data_empty_or_none(self):

        load_data(None)
        load_data(pd.DataFrame())