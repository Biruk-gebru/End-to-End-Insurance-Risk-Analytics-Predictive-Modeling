import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.ensemble import RandomForestRegressor
import xgboost as xgb
import joblib
import logging
import os

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

class ModelTrainer:
    """
    Class to train machine learning models.
    """
    def __init__(self):
        self.model = None

    def train_model(self, X_train, y_train, model_type: str = 'linear_regression', **kwargs):
        """
        Train a model.
        
        Args:
            X_train: Training features.
            y_train: Training target.
            model_type (str): Type of model ('linear_regression', 'random_forest', 'xgboost').
            **kwargs: Hyperparameters for the model.
        """
        logging.info(f"Training {model_type} model...")
        try:
            if model_type == 'linear_regression':
                self.model = LinearRegression(**kwargs)
            elif model_type == 'random_forest':
                self.model = RandomForestRegressor(**kwargs)
            elif model_type == 'xgboost':
                self.model = xgb.XGBRegressor(**kwargs)
            else:
                raise ValueError(f"Unsupported model type: {model_type}")

            self.model.fit(X_train, y_train)
            logging.info("Model trained successfully.")
            return self.model
        except Exception as e:
            logging.error(f"Error training model: {e}")
            raise e

    def save_model(self, filepath: str):
        """
        Save the trained model to a file.
        
        Args:
            filepath (str): Path to save the model.
        """
        logging.info(f"Saving model to {filepath}...")
        try:
            # Ensure directory exists
            os.makedirs(os.path.dirname(filepath), exist_ok=True)
            joblib.dump(self.model, filepath)
            logging.info("Model saved successfully.")
        except Exception as e:
            logging.error(f"Error saving model: {e}")
            raise e
