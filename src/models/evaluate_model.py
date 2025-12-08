import numpy as np
from sklearn.metrics import mean_squared_error, r2_score, mean_absolute_error
import logging

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

class ModelEvaluator:
    """
    Class to evaluate model performance.
    """
    def __init__(self, model, X_test, y_test):
        """
        Initialize with model and test data.
        
        Args:
            model: Trained model.
            X_test: Test features.
            y_test: Test target.
        """
        self.model = model
        self.X_test = X_test
        self.y_test = y_test

    def evaluate(self):
        """
        Calculate evaluation metrics.
        
        Returns:
            dict: Dictionary containing RMSE, R2, and MAE.
        """
        logging.info("Evaluating model...")
        try:
            y_pred = self.model.predict(self.X_test)
            
            mse = mean_squared_error(self.y_test, y_pred)
            rmse = np.sqrt(mse)
            r2 = r2_score(self.y_test, y_pred)
            mae = mean_absolute_error(self.y_test, y_pred)
            
            metrics = {
                'RMSE': rmse,
                'R2': r2,
                'MAE': mae
            }
            
            logging.info(f"Evaluation metrics: {metrics}")
            return metrics
        except Exception as e:
            logging.error(f"Error evaluating model: {e}")
            raise e
