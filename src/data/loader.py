import pandas as pd
import os
import logging

# Configure logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

class DataLoader:
    """
    Class to load data from a file.
    """
    def __init__(self, filepath: str):
        """
        Initialize the DataLoader with the file path.
        
        Args:
            filepath (str): Path to the data file.
        """
        self.filepath = filepath
        self.data = None

    def load_data(self, sep: str = '|', **kwargs) -> pd.DataFrame:
        """
        Load data from the file.
        
        Args:
            sep (str): Separator used in the file. Default is '|'.
            **kwargs: Additional arguments passed to pd.read_csv.
            
        Returns:
            pd.DataFrame: Loaded data.
        """
        if not os.path.exists(self.filepath):
            logging.error(f"File not found: {self.filepath}")
            raise FileNotFoundError(f"File not found: {self.filepath}")

        try:
            logging.info(f"Loading data from {self.filepath}...")
            self.data = pd.read_csv(self.filepath, sep=sep, low_memory=False, **kwargs)
            logging.info(f"Data loaded successfully. Shape: {self.data.shape}")
            return self.data
        except Exception as e:
            logging.error(f"Error loading data: {e}")
            raise e
