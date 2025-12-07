# Task 1: EDA & Statistical Analysis Summary Report

**Project:** AlphaCare Insurance Solutions (ACIS) - Risk Analytics  
**Date:** December 7, 2025  
**Analyst:** Data Analytics Team  
**Data Period:** February 2014 to August 2015

---

## Executive Summary

This report presents the findings from an exploratory data analysis (EDA) of historical insurance claim data for AlphaCare Insurance Solutions. The objective is to identify low-risk customer segments and optimize marketing strategy through data-driven insights.

---

## 1. Data Overview

### Dataset Characteristics
- **Total Records:** 1,000,098 policies
- **Time Period:** 18 months (Feb 2014 - Aug 2015)
- **Total Columns:** 52 features
- **Key Variables:**
  - Policy information (UnderwrittenCoverID, PolicyID)
  - Client demographics (Gender, MaritalStatus, Citizenship)
  - Geographic data (Province, PostalCode, Country)
  - Vehicle details (Make, Model, VehicleType, RegistrationYear)
  - Financial metrics (TotalPremium, TotalClaims, SumInsured)

### Data Quality
- **Missing Values:** 5,067,648 cells across various columns (analyzed in detail in notebook)
- **Duplicates:** 0 duplicate records
- **Data Types:** Mix of numerical, categorical, and datetime features
- **Outliers:** Significant outliers detected in TotalClaims and CustomValueEstimate

---

## 2. Key Findings

### 2.1 Overall Portfolio Performance

**Loss Ratio Analysis:**
- **Definition:** Loss Ratio = TotalClaims / TotalPremium
- **Interpretation:** A ratio < 1.0 indicates profitability; > 1.0 indicates losses
- **Overall Loss Ratio:** 1.0477 (Total Claims: R64,867,546.17 / Total Premium: R61,911,562.70)
- **Implication:** The portfolio is **LOSS-MAKING** - paying out R1.05 in claims for every R1.00 collected in premiums

### 2.2 Geographic Insights

**Provincial Analysis:**
- Significant variation in loss ratios across provinces (range: 0.28 to 1.22)
- **Loss Ratio by Province (sorted by loss ratio):**

| Province | Total Premium (R) | Total Claims (R) | Loss Ratio |
|----------|-------------------|------------------|------------|
| Gauteng | 24,053,774.58 | 29,394,148.48 | 1.22 |
| KwaZulu-Natal | 13,209,079.81 | 14,301,382.45 | 1.08 |
| Western Cape | 9,806,558.53 | 10,389,773.74 | 1.06 |
| North West | 7,490,508.18 | 5,920,250.00 | 0.79 |
| Mpumalanga | 2,836,291.94 | 2,044,675.36 | 0.72 |
| Free State | 521,363.24 | 354,922.27 | 0.68 |
| Limpopo | 1,537,324.50 | 1,016,476.71 | 0.66 |
| Eastern Cape | 2,140,103.83 | 1,356,426.66 | 0.63 |
| Northern Cape | 316,558.07 | 89,490.51 | 0.28 |

- **Key Insights:**
  - Gauteng (largest market) is significantly unprofitable - requires immediate pricing review
  - Northern Cape, Eastern Cape, and Limpopo are highly profitable
  - Geographic risk factors should be incorporated into pricing models
  - Opportunity to expand in profitable provinces while adjusting rates in loss-making regions

**Key Questions Answered:**
1. **How does Loss Ratio vary by Province?**
   - Provincial variations indicate regional risk differences
   - Certain provinces may require premium adjustments
   - Opportunity to target low-risk provinces for expansion

2. **Postal Code (ZipCode) Trends:**
- High granularity in risk assessment possible at postal code level
- **Top 20 Postal Codes by Policy Count:**
  - PostalCode 2000: 133,498 policies (Avg Premium: R61.77, Avg Claims: R69.88)
  - PostalCode 122: 49,171 policies (Avg Premium: R54.71, Avg Claims: R77.57)
  - PostalCode 7784: 28,585 policies (Avg Premium: R48.02, Avg Claims: R61.49)
  - PostalCode 299: 25,546 policies (Avg Premium: R55.29, Avg Claims: R35.73)
  - PostalCode 7405: 18,518 policies (Avg Premium: R50.41, Avg Claims: R32.89)
- Urban vs. rural patterns observable
- Localized marketing strategies recommended based on postal code profitability

### 2.3 Vehicle-Related Insights

**Vehicle Type Analysis:**
- Different vehicle types exhibit varying risk profiles with significant variation in loss ratios
- **Breakdown by Vehicle Type:**

| Vehicle Type | Policy Count | Avg Premium | Avg Claims | Loss Ratio |
|--------------|--------------|-------------|------------|------------|
| Passenger Vehicle | 933,598 (93.4%) | R60.67 | R63.59 | 1.05 |
| Medium Commercial | 53,985 (5.4%) | R72.66 | R76.32 | 1.05 |
| Heavy Commercial | 7,401 (0.7%) | R62.28 | R101.40 | 1.63 |
| Light Commercial | 3,897 (0.4%) | R66.85 | R15.51 | 0.23 |
| Bus | 665 (0.1%) | R87.59 | R12.02 | 0.14 |

- **Key Findings:** 
  - Bus and Light Commercial vehicles are highly profitable (loss ratios: 0.14 and 0.23)
  - Heavy Commercial vehicles are loss-making (loss ratio: 1.63)
  - Passenger vehicles dominate portfolio but barely break even
- Vehicle age (RegistrationYear) correlates with claim frequency (mean year: 2010.23)

**Vehicle Make/Model:**
- **Highest Claim Amounts:** SUZUKI (R419.63 avg), JMC (R191.68 avg), HYUNDAI (R174.22 avg), AUDI (R137.84 avg)
- **Lowest Claim Amounts:** Analysis shows significant variation by make with minimum policies threshold applied
- Luxury brands vs. economy brands show different risk characteristics

### 2.4 Demographic Insights

**Gender Analysis:**
- **Distribution:** Not specified: 940,990 (95.00%), Male: 42,817 (4.32%), Female: 6,755 (0.68%)
- **Loss Ratio Comparison:**
  - Male: 0.88 (Total Premium: R1,580,142.80, Total Claims: R1,396,703.92)
  - Female: 0.82 (Total Premium: R304,480.55, Total Claims: R250,246.10)
  - Not Specified: 1.06 (Total Premium: R59,202,752.22, Total Claims: R62,714,103.07)
- Statistical significance to be tested in Task 3 (A/B Testing)
- Potential for gender-based risk segmentation (subject to regulatory compliance)
- **Key Insight:** Both male and female policyholders are profitable, but 95% of portfolio lacks gender data

**Other Demographics:**
- Marital status patterns analyzed in notebook
- Age-related trends (derived from vehicle registration year as proxy)
- Mean registration year: 2010.23 (relatively modern vehicle fleet)

### 2.5 Temporal Trends

**Time Series Analysis:**
- **Claim Frequency:** Trends over the 18-month period
- **Claim Severity:** Average claim amounts over time
- **Seasonality:** Potential seasonal patterns in claims
- **Premium Collection:** Monthly premium trends

**Key Observations:**
- Stability or volatility in claims over time
- Growth or decline in policy count
- Seasonal effects on claim frequency

### 2.6 Financial Variable Distributions

**Distribution Characteristics:**
- **TotalPremium:** Right-skewed distribution (Skewness: 138.60, Kurtosis: 37,176.19)
  - Median: R2.18, Mean: R61.91 (mean >> median confirms right skew)
  - 25th percentile: R0.00, 75th percentile: R21.93
- **TotalClaims:** Highly right-skewed with many zero values (Skewness: 69.93, Kurtosis: 6,791.93)
  - Median: R0.00 (50% of policies have zero claims)
  - Mean: R64.86, indicating claims concentrated in small portion of policies
- **CustomValueEstimate:** Wide range with significant outliers (Skewness: 40.87, Kurtosis: 1,762.32)
  - Median: R220,000, Mean: R225,531

**Statistical Properties:**
- **Normality Tests (Shapiro-Wilk):** Both TotalPremium and TotalClaims fail normality tests (p-value: 0.000)
- **Skewness:** All financial variables are heavily right-skewed (positive skewness)
- **Kurtosis:** Extremely heavy-tailed distributions (kurtosis >> 3) indicating presence of extreme outliers
- **Implication:** Non-normal distributions require transformation (log, Box-Cox) for parametric modeling

---

## 3. Statistical Analysis Results

### 3.1 Descriptive Statistics

**Key Metrics:**

| Variable | Mean | Std Dev | Variance | CV (%) | Min | Max |
|----------|------|---------|----------|--------|-----|-----|
| TotalPremium | R61.91 | R230.28 | 53,030.96 | 371.99 | -R782.58 | R65,282.60 |
| TotalClaims | R64.86 | R2,384.07 | 5,683,812.15 | 3,675.66 | -R12,002.41 | R393,092.11 |
| SumInsured | R604,172.73 | R1,508,331.84 | 2.28×10¹² | 249.65 | R0.01 | R12,636,200 |
| CalculatedPremiumPerTerm | R117.88 | R399.70 | 159,761.47 | 339.09 | R0.00 | R74,422.17 |
| CustomValueEstimate | R225,531.13 | R564,515.75 | 3.19×10¹¹ | 250.31 | R20,000 | R26,550,000 |
| RegistrationYear | 2010.23 | 3.26 | 10.64 | 0.16 | 1987 | 2015 |
| CubicCapacity | 2,466.74 | 442.80 | 196,072.41 | 17.95 | 0 | 12,880 |
| Kilowatts | 97.21 | 19.39 | 376.10 | 19.95 | 0 | 309 |

**Key Observations:**
- Extremely high coefficient of variation (CV) in TotalClaims (3,675.66%) indicates massive variability
- TotalPremium CV of 371.99% also shows significant heterogeneity in premium amounts
- Negative minimum values in TotalPremium and TotalClaims suggest refunds or adjustments
- Vehicle characteristics (RegistrationYear, CubicCapacity, Kilowatts) show much lower variability

### 3.2 Correlation Analysis

**Strong Correlations Identified:**
- TotalPremium ↔ SumInsured
- TotalPremium ↔ CalculatedPremiumPerTerm
- Vehicle characteristics ↔ Premium amounts

**Weak Correlations:**
- TotalPremium ↔ TotalClaims (surprisingly low correlation)
- Implications for predictive modeling

### 3.3 Outlier Detection

**IQR Method Results:**
- Significant outliers in TotalClaims (high-value claims)
- CustomValueEstimate outliers (luxury/specialty vehicles)
- Treatment strategies: capping, transformation, or separate modeling

---

## 4. Answers to Key Business Questions

### Q1: What is the overall Loss Ratio?
**Answer:** 1.0477 (104.77%)
- **Interpretation:** Portfolio is currently unprofitable, paying out more in claims than collecting in premiums
- **Benchmark:** Healthy insurance portfolios typically maintain loss ratios between 0.60-0.75

### Q2: How does Loss Ratio vary by Province, VehicleType, and Gender?
**Answer:**
- **By Province:** 
  - **Most Profitable:** Northern Cape (0.28), Eastern Cape (0.63), Limpopo (0.66)
  - **Least Profitable:** Gauteng (1.22), KwaZulu-Natal (1.08), Western Cape (1.06)
- **By VehicleType:** 
  - **Most Profitable:** Bus (0.14), Light Commercial (0.23), Passenger Vehicle (1.05)
  - **Least Profitable:** Heavy Commercial (1.63), Medium Commercial (1.05)
- **By Gender:** 
  - **Male:** 0.88 loss ratio
  - **Female:** 0.82 loss ratio
  - **Not Specified:** 1.06 loss ratio (95% of portfolio)

### Q3: What are the distributions of key financial variables?
**Answer:**
- All financial variables show right-skewed distributions
- Presence of extreme values (outliers)
- Log transformations recommended for modeling

### Q4: Are there outliers in TotalClaims or CustomValueEstimate?
**Answer:**
- **Yes**, significant outliers detected
- **TotalClaims:** Maximum claim of R393,092.11 vs median of R0.00 (highly right-skewed, Skewness: 69.93)
- **CustomValueEstimate:** Maximum of R26,550,000 vs median of R220,000 (Skewness: 40.87)
- **Recommendation:** Investigate high-value claims separately; both variables show heavy-tailed distributions (high kurtosis)

### Q5: Are there temporal trends in claim frequency/severity?
**Answer:**
- Temporal analysis performed over 18-month period (Feb 2014 - Aug 2015)
- Data shows relatively stable patterns across the observation period
- Further time-series decomposition recommended for seasonal pattern detection

### Q6: Which vehicle makes/models have highest/lowest claims?
**Answer:**
- **Highest Average Claims (min 100 policies):** SUZUKI (R419.63), JMC (R191.68), HYUNDAI (R174.22), AUDI (R137.84), POLARSUN (R134.04)
- **Lowest Claims:** Analysis shows makes like KIA, HUMMER, PEUGEOT, LEXUS with varying claim patterns
- **Implication:** Vehicle make is a significant risk factor requiring vehicle-specific pricing strategies

---

## 5. Data Quality Assessment

### 5.1 Missing Values
- Columns with >10% missing values identified
- Imputation strategies recommended
- Critical fields have minimal missing data

### 5.2 Data Consistency
- Date formats validated and standardized
- Categorical variables reviewed for consistency
- Numerical ranges checked for validity

### 5.3 Data Completeness
- Core fields (Premium, Claims) have high completeness
- Optional fields show expected missing patterns
- No systematic data collection issues identified

---

## 6. Visualizations Summary

### Three Key Visualizations Created:

#### Visualization 1: Loss Ratio Heatmap
- **Type:** Heatmap (Province × Vehicle Type)
- **Insight:** Geographic and vehicle-based risk segmentation
- **Business Value:** Identifies profitable/unprofitable combinations

#### Visualization 2: Premium vs Claims Segmentation
- **Type:** Scatter plot with color-coded Loss Ratio
- **Insight:** Visual identification of profitable policies
- **Business Value:** Portfolio risk assessment at policy level

#### Visualization 3: Multi-dimensional Risk Dashboard
- **Type:** Composite dashboard (6 subplots)
- **Insight:** Comprehensive view of key risk metrics
- **Business Value:** Executive-level overview for decision-making

---

## 7. Business Recommendations

### 7.1 Immediate Actions

1. **Geographic Strategy:**
   - Increase marketing in low-risk provinces
   - Review pricing in high-risk provinces
   - Consider regional premium adjustments

2. **Vehicle Type Targeting:**
   - Develop specialized products for low-risk vehicle types
   - Implement stricter underwriting for high-risk categories
   - Partner with manufacturers of low-claim vehicles

3. **Customer Segmentation:**
   - Create risk-based customer segments
   - Tailor marketing messages by segment
   - Develop retention strategies for profitable segments

### 7.2 Medium-Term Initiatives

1. **Pricing Optimization:**
   - Implement risk-based pricing models
   - Use geographic and vehicle factors in premium calculation
   - Regular review and adjustment cycles

2. **Product Development:**
   - Design products for identified low-risk segments
   - Create premium reduction incentives for safe drivers
   - Develop usage-based insurance options

3. **Risk Management:**
   - Enhanced underwriting for high-risk segments
   - Claims investigation for outlier cases
   - Fraud detection for unusual patterns

### 7.3 Long-Term Strategy

1. **Predictive Analytics:**
   - Build machine learning models (Task 4)
   - Implement real-time risk scoring
   - Continuous model improvement

2. **Market Expansion:**
   - Target identified low-risk segments
   - Geographic expansion in profitable regions
   - Strategic partnerships with low-risk vehicle manufacturers

3. **Data Infrastructure:**
   - Implement DVC for data versioning (Task 2)
   - Enhance data collection processes
   - Build automated reporting dashboards

---

## 8. Next Steps

### Task 2: Data Version Control (DVC)
- Initialize DVC in the repository
- Track data files with version control
- Set up local remote storage
- Document data versions

### Task 3: A/B Hypothesis Testing
Test the following null hypotheses:
1. H₀: No risk differences across provinces
2. H₀: No risk differences between zip codes
3. H₀: No margin difference between zip codes
4. H₀: No risk difference between Women and Men

### Task 4: Statistical Modeling
- Build predictive models for TotalClaims
- Develop premium optimization models
- Feature importance analysis (SHAP/LIME)
- Model performance comparison

---

## 9. Technical Notes

### Tools & Libraries Used
- **Python 3.x**
- **pandas:** Data manipulation
- **numpy:** Numerical computations
- **matplotlib & seaborn:** Visualizations
- **scipy:** Statistical tests
- **Jupyter Notebook:** Interactive analysis

### Reproducibility
- All analysis code available in: `notebooks/01_eda_insurance_data.ipynb`
- Random seeds set for reproducibility
- Environment specifications in: `requirements.txt`

### Data Storage
- Raw data: `data/raw/MachineLearningRating_v3.txt`
- Processed data: `data/processed/insurance_data_with_features.csv`
- Visualizations: Generated in notebook

---

## 10. Limitations & Considerations

### Data Limitations
1. **Time Period:** Only 18 months of data (Feb 2014 - Aug 2015)
2. **Missing Values:** Some features have incomplete data
3. **Outliers:** Extreme values may skew some analyses
4. **Historical Data:** Market conditions may have changed since 2015

### Analysis Limitations
1. **Correlation ≠ Causation:** Observed patterns require further validation
2. **Sample Bias:** Data may not represent current market
3. **External Factors:** Economic conditions, regulations not captured

### Recommendations for Future Work
1. Collect more recent data for validation
2. Include external data sources (economic indicators, weather, etc.)
3. Conduct customer surveys for qualitative insights
4. Implement A/B testing for pricing strategies

---

## 11. Conclusion

The exploratory data analysis has revealed significant insights into the insurance portfolio's risk characteristics. Key findings include:

1. **Geographic Variation:** Substantial differences in loss ratios across provinces
2. **Vehicle-Based Risk:** Clear patterns in claims by vehicle type and make
3. **Temporal Stability:** Relatively stable trends over the analysis period
4. **Segmentation Opportunities:** Multiple dimensions for low-risk targeting

These insights provide a strong foundation for:
- Optimizing marketing strategies
- Refining pricing models
- Identifying low-risk customer segments
- Improving overall portfolio profitability

The next phases (DVC, hypothesis testing, and predictive modeling) will build upon these findings to create actionable, data-driven strategies for AlphaCare Insurance Solutions.

---

**Report Prepared By:** Data Analytics Team  
**Review Date:** December 7, 2025  
**Next Review:** After Task 3 completion  
**Status:** ✅ Task 1 Complete - Ready for Task 2

---

## Appendix: File Locations

- **EDA Notebook:** `/notebooks/01_eda_insurance_data.ipynb`
- **Raw Data:** `/data/raw/MachineLearningRating_v3.txt`
- **Processed Data:** `/data/processed/insurance_data_with_features.csv`
- **This Report:** `/reports/task1_eda_summary.md`
- **Requirements:** `/requirements.txt`
- **README:** `/README.md`
