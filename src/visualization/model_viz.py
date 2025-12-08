import shap
import matplotlib.pyplot as plt
import logging
import os

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

class ModelVisualizer:
    """
    Class to visualize model insights.
    """
    def __init__(self, model, X_train, X_test):
        """
        Initialize with model and data.
        
        Args:
            model: Trained model.
            X_train: Training features (for SHAP background).
            X_test: Test features (for SHAP values).
        """
        self.model = model
        self.X_train = X_train
        self.X_test = X_test

    def plot_feature_importance(self, save_path: str = None):
        """
        Plot feature importance using SHAP.
        
        Args:
            save_path (str): Path to save the plot.
        """
        logging.info("Generating SHAP feature importance plot...")
        try:
            # Create object that can calculate shap values
            # For tree-based models (RF, XGBoost), use TreeExplainer
            # For Linear Regression, use LinearExplainer or KernelExplainer
            
            model_type = type(self.model).__name__
            
            if 'XGB' in model_type or 'RandomForest' in model_type:
                explainer = shap.TreeExplainer(self.model)
                shap_values = explainer.shap_values(self.X_test)
            elif 'LinearRegression' in model_type:
                explainer = shap.LinearExplainer(self.model, self.X_train)
                shap_values = explainer.shap_values(self.X_test)
            else:
                # Fallback to KernelExplainer (slower)
                explainer = shap.KernelExplainer(self.model.predict, self.X_train.iloc[:100]) # Use subset for speed
                shap_values = explainer.shap_values(self.X_test)

            plt.figure()
            shap.summary_plot(shap_values, self.X_test, show=False)
            
            if save_path:
                os.makedirs(os.path.dirname(save_path), exist_ok=True)
                plt.savefig(save_path, bbox_inches='tight')
                logging.info(f"SHAP plot saved to {save_path}")
            else:
                plt.show()
                
            plt.close()
        except Exception as e:
            logging.error(f"Error generating SHAP plot: {e}")
            # Don't raise, just log, so pipeline doesn't crash on viz
