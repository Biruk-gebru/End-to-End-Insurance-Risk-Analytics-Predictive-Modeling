# Task 3: A/B Hypothesis Testing Results

## Executive Summary
We conducted statistical hypothesis testing to validate key assumptions about risk drivers (Claim Frequency and Severity) and Profit Margin. The analysis was performed on the `MachineLearningRating_v3` dataset.

## Hypotheses and Results

### 1. Risk Differences Across Provinces
**Null Hypothesis ($H_0$):** There are no risk differences across provinces.
- **Claim Frequency (Chi-squared test):**
  - p-value: $5.93 \times 10^{-19}$
  - **Result:** Reject $H_0$. There is a statistically significant difference in claim frequency across provinces.
- **Claim Severity (ANOVA):**
  - p-value: $6.30 \times 10^{-6}$
  - **Result:** Reject $H_0$. There is a statistically significant difference in the average claim amount (severity) across provinces.

**Business Implication:** Geographic location (Province) is a strong determinant of risk. Premiums should be adjusted based on the province to reflect the varying risk levels.

### 2. Risk Differences Between Zip Codes
**Null Hypothesis ($H_0$):** There are no risk differences between zip codes.
- **Claim Frequency (Chi-squared test):**
  - p-value: $3.15 \times 10^{-30}$
  - **Result:** Reject $H_0$. There is a statistically significant difference in claim frequency across zip codes.
- **Claim Severity (ANOVA):**
  - p-value: $1.38 \times 10^{-5}$
  - **Result:** Reject $H_0$. There is a statistically significant difference in claim severity across zip codes.

**Business Implication:** Similar to provinces, granular location data (Zip Code) is highly predictive of risk. This supports a more granular rating structure.

### 3. Margin (Profit) Differences Between Zip Codes
**Null Hypothesis ($H_0$):** There is no significant margin (profit) difference between zip codes.
- **Margin (ANOVA):**
  - p-value: $0.9702$
  - **Result:** Fail to reject $H_0$. We did not find statistically significant evidence of margin differences across zip codes.

**Business Implication:** While risk (claims) varies by zip code, the current pricing structure (premiums) might already be accounting for this to some extent, or the variance in margins is high within zip codes. It suggests that while costs differ, the *profitability* per policy might be relatively stable across locations under the current pricing model.

### 4. Risk Differences Between Women and Men
**Null Hypothesis ($H_0$):** There is no significant risk difference between Women and Men.
- **Claim Frequency (Chi-squared test):**
  - p-value: $0.9515$
  - **Result:** Fail to reject $H_0$. No significant difference in claim frequency between genders.
- **Claim Severity (T-test):**
  - p-value: $0.5680$
  - **Result:** Fail to reject $H_0$. No significant difference in claim severity between genders.

**Business Implication:** Gender does not appear to be a significant discriminator for risk in this dataset. Pricing models should likely prioritize other factors (like location and vehicle type) over gender, or remove gender as a rating factor if regulations or strategy dictate.

## Conclusion
The analysis confirms that **geography (Province and Zip Code)** plays a crucial role in determining insurance risk, both in terms of frequency and severity. However, **Gender** does not show a statistically significant impact on risk. Additionally, **Profit Margins** do not significantly vary by zip code, suggesting the current premium structure might be balancing out the location-based risks effectively in terms of profit, or that other factors drive margin variability.
