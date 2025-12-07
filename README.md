# End-to-End Insurance Risk Analytics & Predictive Modeling

## 📊 Project Overview

This project analyzes historical insurance claim data from **AlphaCare Insurance Solutions (ACIS)** to optimize marketing strategy and identify "low-risk" targets for premium reduction. The analysis covers the period from February 2014 to August 2015.

## 🎯 Business Objective

Develop cutting-edge risk and predictive analytics for car insurance planning and marketing in South Africa. The goal is to:
- Optimize marketing strategy
- Discover "low-risk" targets for premium reduction
- Attract new clients through data-driven insights

## 📁 Project Structure

```
prod/
├── .github/
│   └── workflows/          # CI/CD pipelines
├── data/
│   ├── raw/               # Original data files
│   └── processed/         # Cleaned and processed data
├── notebooks/             # Jupyter notebooks for analysis
├── src/                   # Source code
│   ├── data/             # Data processing scripts
│   ├── features/         # Feature engineering
│   ├── models/           # Model training and evaluation
│   └── visualization/    # Visualization utilities
├── tests/                # Unit tests
├── reports/              # Analysis reports and findings
├── requirements.txt      # Python dependencies
└── README.md            # This file
```

## 🚀 Tasks

### Task 1: Git & GitHub + EDA & Stats
- ✅ Git repository setup
- 🔄 Exploratory Data Analysis (EDA)
- 🔄 Statistical analysis and insights
- 🔄 Data quality assessment

### Task 2: Data Version Control (DVC)
- ⏳ DVC installation and initialization
- ⏳ Local remote storage setup
- ⏳ Data versioning

### Task 3: A/B Hypothesis Testing
- ⏳ Test risk differences across provinces
- ⏳ Test risk differences between zip codes
- ⏳ Test margin differences between zip codes
- ⏳ Test risk differences between genders

### Task 4: Statistical Modeling
- ⏳ Data preparation and feature engineering
- ⏳ Model building (Linear Regression, Random Forests, XGBoost)
- ⏳ Model evaluation and comparison
- ⏳ Feature importance analysis (SHAP/LIME)

## 📊 Key Metrics

- **Loss Ratio**: TotalClaims / TotalPremium
- **Claim Frequency**: Proportion of policies with at least one claim
- **Claim Severity**: Average claim amount
- **Margin**: TotalPremium - TotalClaims

## 🛠️ Technologies Used

- **Python 3.x**
- **Pandas** - Data manipulation
- **NumPy** - Numerical computing
- **Scikit-learn** - Machine learning
- **XGBoost** - Gradient boosting
- **Matplotlib/Seaborn** - Visualization
- **SHAP/LIME** - Model interpretability
- **DVC** - Data version control
- **GitHub Actions** - CI/CD

## 📦 Installation

```bash
# Clone the repository
git clone <repository-url>
cd prod

# Install dependencies
pip install -r requirements.txt

# Initialize DVC
dvc init
dvc remote add -d localstorage /path/to/your/local/storage
```

## 🔄 Workflow

1. **Branch Strategy**: Each task has its own branch (`task-1`, `task-2`, `task-3`, `task-4`)
2. **Commits**: Minimum 3 commits per day with descriptive messages
3. **Pull Requests**: Merge branches to main via PR after task completion
4. **Code Review**: All PRs require review before merging

## 📅 Key Dates

- **Challenge Introduction**: Dec 03, 2025 - 10:30 AM UTC
- **Interim Submission**: Dec 07, 2025 - 8:00 PM UTC (Task 1 & 2)
- **Final Submission**: Dec 09, 2025 - 8:00 PM UTC (All tasks)

## 👥 Team

- **Facilitators**: Kerod, Mahbubah, Filimon

## 📝 License

This project is part of the 10 Academy AI Mastery program.

## 🔗 References

- [Insurance Analytics Resources](https://www.fsrao.ca/media/11501/download)
- [A/B Testing Guide](https://medium.com/tiket-com/a-b-testing-hypothesis-testing-f9624ea5580e)
- [DVC Documentation](https://dvc.org/)
- [Statistical Modeling Resources](https://www.heavy.ai/technical-glossary/statistical-modeling)
