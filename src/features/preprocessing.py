import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder, StandardScaler
from sklearn.impute import SimpleImputer
import logging

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

class Preprocessor:
    """
    Class for data preprocessing and feature engineering.
    """
    def __init__(self, df: pd.DataFrame):
        """
        Initialize with a DataFrame.
        
        Args:
            df (pd.DataFrame): Input DataFrame.
        """
        self.df = df

    def handle_missing_values(self, strategy: str = 'mean', columns: list = None):
        """
        Handle missing values using SimpleImputer.
        
        Args:
            strategy (str): Imputation strategy ('mean', 'median', 'most_frequent', 'constant').
            columns (list): List of columns to impute. If None, imputes all compatible columns.
        """
        logging.info("Handling missing values...")
        try:
            if columns is None:
                # Select numerical columns for mean/median, categorical for most_frequent
                if strategy in ['mean', 'median']:
                    columns = self.df.select_dtypes(include=[np.number]).columns.tolist()
                else:
                    columns = self.df.columns.tolist()
            
            # Ensure columns is a list
            if not isinstance(columns, list):
                columns = list(columns)

            # Check for fully empty columns and drop them
            # This prevents SimpleImputer from dropping them and causing shape mismatch
            cols_to_drop = [col for col in columns if self.df[col].isnull().all()]
            if cols_to_drop:
                logging.warning(f"Dropping columns with all missing values: {cols_to_drop}")
                self.df.drop(columns=cols_to_drop, inplace=True)
                columns = [col for col in columns if col not in cols_to_drop]

            if not columns:
                logging.warning("No columns to impute after dropping empty ones.")
                return self.df

            imputer = SimpleImputer(strategy=strategy)
            self.df[columns] = imputer.fit_transform(self.df[columns])
            logging.info("Missing values handled.")
            return self.df
        except Exception as e:
            logging.error(f"Error handling missing values: {e}")
            raise e

    def encode_categorical_data(self, columns: list = None, method: str = 'label'):
        """
        Encode categorical columns.
        
        Args:
            columns (list): List of categorical columns to encode.
            method (str): 'label' for LabelEncoder, 'onehot' for OneHotEncoder (get_dummies).
        """
        logging.info("Encoding categorical data...")
        try:
            if columns is None:
                columns = self.df.select_dtypes(include=['object', 'category']).columns

            if method == 'label':
                le = LabelEncoder()
                for col in columns:
                    # Convert to string to ensure consistency
                    self.df[col] = self.df[col].astype(str)
                    self.df[col] = le.fit_transform(self.df[col])
            elif method == 'onehot':
                self.df = pd.get_dummies(self.df, columns=columns, drop_first=True)
            
            logging.info("Categorical data encoded.")
            return self.df
        except Exception as e:
            logging.error(f"Error encoding categorical data: {e}")
            raise e

    def split_data(self, target_col: str, test_size: float = 0.2, random_state: int = 42):
        """
        Split data into training and testing sets.
        
        Args:
            target_col (str): Name of the target column.
            test_size (float): Proportion of the dataset to include in the test split.
            random_state (int): Random seed.
            
        Returns:
            tuple: X_train, X_test, y_train, y_test
        """
        logging.info("Splitting data...")
        try:
            X = self.df.drop(columns=[target_col])
            y = self.df[target_col]
            
            X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=test_size, random_state=random_state)
            logging.info(f"Data split into train ({X_train.shape}) and test ({X_test.shape}).")
            return X_train, X_test, y_train, y_test
        except Exception as e:
            logging.error(f"Error splitting data: {e}")
            raise e
