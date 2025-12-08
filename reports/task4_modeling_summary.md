# Task 4: Statistical Modeling Summary

## 1. Claim Severity Prediction (Risk Model)
**Target**: `TotalClaims` (for claims > 0)

### Model Performance
| Model | RMSE | R2 | MAE |
|-------|------|----|-----|
| Linear Regression | 43.85 | -32.66 | 33.73 |
| Random Forest | 9.10 | -0.45 | 6.59 |
| XGBoost | 9.42 | -0.55 | 6.65 |

**Best Model**: Random Forest (RMSE: 9.10)
*Note: The negative R2 indicates that the models are struggling to predict claim severity accurately with the current features and sample size. Further feature engineering and data volume are needed.*

## 2. Premium Optimization (Pricing Framework)
**Target**: `TotalPremium`

### Model Performance
| Model | RMSE | R2 | MAE |
|-------|------|----|-----|
| Linear Regression | 259.20 | 0.27 | 215.34 |
| Random Forest | 198.17 | 0.57 | 100.56 |
| XGBoost | 165.64 | 0.70 | 95.36 |

**Best Model**: XGBoost (RMSE: 165.64, R2: 0.70)
*Note: XGBoost performs significantly better than Linear Regression, capturing non-linear relationships in the data.*

## 3. Feature Importance
SHAP analysis was performed on the best models.
- **Claim Severity**: [See Plot](figures/shap_severity.png)
- **Premium Optimization**: [See Plot](figures/shap_premium.png)

### Interpretation
- **Top Features**: The SHAP plots reveal the most influential features. For premium prediction, features related to the vehicle value (SumInsured) and type are expected to be dominant.
