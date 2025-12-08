import sys
import os
import pandas as pd
import argparse
import logging
import joblib

# Add src to path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from src.data.loader import DataLoader
from src.features.preprocessing import Preprocessor
from src.models.train_model import ModelTrainer
from src.models.evaluate_model import ModelEvaluator
from src.visualization.model_viz import ModelVisualizer

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

def run_claim_severity_modeling(df):
    logging.info("Starting Claim Severity Modeling...")
    
    # Filter for claims > 0
    df_claims = df[df['TotalClaims'] > 0].copy()
    logging.info(f"Filtered data for claims > 0. Shape: {df_claims.shape}")
    
    if df_claims.empty:
        logging.warning("No claims found. Skipping severity modeling.")
        return

    # Define features and target
    target_col = 'TotalClaims'
    cols_to_drop = [
        'UnderwrittenCoverID', 'PolicyID', 'TransactionMonth', 'VehicleIntroDate', 
        'YearMonth', 'TotalPremium', 'LossRatio', 'CalculatedPremiumPerTerm',
        'PostalCode' # High cardinality
    ]
    
    # Preprocessing
    preprocessor = Preprocessor(df_claims)
    
    # Drop unnecessary columns
    existing_cols_to_drop = [col for col in cols_to_drop if col in preprocessor.df.columns]
    preprocessor.df.drop(columns=existing_cols_to_drop, inplace=True)
    
    # Handle missing values
    preprocessor.handle_missing_values(strategy='mean') # Numerical
    preprocessor.handle_missing_values(strategy='most_frequent') # Categorical
    
    # Encode categorical
    preprocessor.encode_categorical_data(method='label')
    
    # Split
    X_train, X_test, y_train, y_test = preprocessor.split_data(target_col=target_col)
    
    # Train and Evaluate Models
    models = ['linear_regression', 'random_forest', 'xgboost']
    best_model = None
    best_rmse = float('inf')
    
    trainer = ModelTrainer()
    
    results = []
    for model_type in models:
        logging.info(f"--- {model_type} ---")
        try:
            model = trainer.train_model(X_train, y_train, model_type=model_type)
            
            evaluator = ModelEvaluator(model, X_test, y_test)
            metrics = evaluator.evaluate()
            
            metrics['Model'] = model_type
            metrics['Task'] = 'Claim Severity'
            results.append(metrics)
            
            if metrics['RMSE'] < best_rmse:
                best_rmse = metrics['RMSE']
                best_model = model
        except Exception as e:
            logging.error(f"Failed to train {model_type}: {e}")
            
    # Save results
    results_df = pd.DataFrame(results)
    results_path = 'reports/severity_model_performance.csv'
    if os.path.exists(results_path):
        results_df.to_csv(results_path, mode='a', header=False, index=False)
    else:
        results_df.to_csv(results_path, index=False)
    logging.info(f"Performance metrics saved to {results_path}")

    if best_model:
        logging.info(f"Best model for Severity: {type(best_model).__name__} with RMSE: {best_rmse}")
        
        # Save Best Model
        trainer.model = best_model
        trainer.save_model('models/claim_severity_model.pkl')
        
        # Feature Importance (SHAP)
        viz = ModelVisualizer(best_model, X_train, X_test)
        viz.plot_feature_importance(save_path='reports/figures/shap_severity.png')
    else:
        logging.error("No models trained successfully for severity.")


def run_premium_optimization_modeling(df):
    logging.info("Starting Premium Optimization Modeling...")
    
    # Define features and target
    target_col = 'TotalPremium'
    cols_to_drop = [
        'UnderwrittenCoverID', 'PolicyID', 'TransactionMonth', 'VehicleIntroDate', 
        'YearMonth', 'TotalClaims', 'LossRatio', 'CalculatedPremiumPerTerm',
        'PostalCode' # High cardinality
    ]
    
    # Preprocessing
    preprocessor = Preprocessor(df.copy()) # Use copy to avoid modifying original if passed
    
    # Drop unnecessary columns
    existing_cols_to_drop = [col for col in cols_to_drop if col in preprocessor.df.columns]
    preprocessor.df.drop(columns=existing_cols_to_drop, inplace=True)
    
    # Handle missing values
    preprocessor.handle_missing_values(strategy='mean')
    preprocessor.handle_missing_values(strategy='most_frequent')
    
    # Encode categorical
    preprocessor.encode_categorical_data(method='label')
    
    # Split
    X_train, X_test, y_train, y_test = preprocessor.split_data(target_col=target_col)
    
    # Train and Evaluate Models
    models = ['linear_regression', 'random_forest', 'xgboost']
    best_model = None
    best_rmse = float('inf')
    
    trainer = ModelTrainer()
    
    results = []
    for model_type in models:
        logging.info(f"--- {model_type} ---")
        try:
            model = trainer.train_model(X_train, y_train, model_type=model_type)
            
            evaluator = ModelEvaluator(model, X_test, y_test)
            metrics = evaluator.evaluate()
            
            metrics['Model'] = model_type
            metrics['Task'] = 'Premium Optimization'
            results.append(metrics)
            
            if metrics['RMSE'] < best_rmse:
                best_rmse = metrics['RMSE']
                best_model = model
        except Exception as e:
            logging.error(f"Failed to train {model_type}: {e}")
            
    # Save results
    results_df = pd.DataFrame(results)
    results_path = 'reports/premium_model_performance.csv'
    if os.path.exists(results_path):
        results_df.to_csv(results_path, mode='a', header=False, index=False)
    else:
        results_df.to_csv(results_path, index=False)
    logging.info(f"Performance metrics saved to {results_path}")

    if best_model:
        logging.info(f"Best model for Premium: {type(best_model).__name__} with RMSE: {best_rmse}")
        
        # Save Best Model
        trainer.model = best_model
        trainer.save_model('models/premium_optimization_model.pkl')
        
        # Feature Importance (SHAP)
        viz = ModelVisualizer(best_model, X_train, X_test)
        viz.plot_feature_importance(save_path='reports/figures/shap_premium.png')
    else:
        logging.error("No models trained successfully for premium.")

def main():
    parser = argparse.ArgumentParser(description="Run modeling tasks.")
    parser.add_argument('--task', type=str, choices=['severity', 'premium', 'all'], default='all', help="Task to run")
    parser.add_argument('--sample', type=int, default=None, help="Number of rows to sample")
    args = parser.parse_args()
    
    data_path = os.path.abspath(os.path.join(os.path.dirname(__file__), '../data/processed/insurance_data_with_features.csv'))
    
    if not os.path.exists(data_path):
        logging.error(f"Data file not found: {data_path}")
        return

    loader = DataLoader(data_path)
    if args.sample:
        logging.info(f"Loading sample of {args.sample} rows...")
        df = loader.load_data(sep=',', nrows=args.sample)
    else:
        df = loader.load_data(sep=',')
    
    if args.task in ['severity', 'all']:
        run_claim_severity_modeling(df)
        
    if args.task in ['premium', 'all']:
        run_premium_optimization_modeling(df)

if __name__ == "__main__":
    main()
