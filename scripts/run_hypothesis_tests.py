import sys
import os
import pandas as pd
import numpy as np

# Add src to path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from src.data.loader import DataLoader
from src.analysis.hypothesis_testing import HypothesisTester

def main():
    # Paths
    data_path = os.path.abspath(os.path.join(os.path.dirname(__file__), '../data/raw/MachineLearningRating_v3.txt'))
    
    # 1. Load Data
    loader = DataLoader(data_path)
    # Load all data for accurate stats
    df = loader.load_data()
    
    # 2. Prepare Data for Hypothesis Testing
    print("Preparing data...")
    
    # Create 'HasClaim' column (1 if TotalClaims > 0, else 0)
    df['HasClaim'] = df['TotalClaims'].apply(lambda x: 1 if x > 0 else 0)
    
    # Create 'Margin' column
    df['Margin'] = df['TotalPremium'] - df['TotalClaims']
    
    # Filter for Claim Severity (only claimants)
    df_claimants = df[df['HasClaim'] == 1].copy()
    
    tester = HypothesisTester(df)
    tester_claimants = HypothesisTester(df_claimants)
    
    results = []

    # ---------------------------------------------------------
    # Hypothesis 1: Risk differences across provinces
    # ---------------------------------------------------------
    print("\n--- Hypothesis 1: Risk differences across provinces ---")
    # H0: No difference in Claim Frequency across provinces
    res1_freq = tester.test_chi2(group_col='Province', target_col='HasClaim')
    results.append(res1_freq)
    print(f"Claim Frequency (Chi2): p-value = {res1_freq['p_value']:.4e} -> {'Reject H0' if res1_freq['significant'] else 'Fail to reject H0'}")
    
    # H0: No difference in Claim Severity across provinces (ANOVA)
    res1_sev = tester_claimants.test_anova(group_col='Province', target_col='TotalClaims')
    results.append(res1_sev)
    print(f"Claim Severity (ANOVA): p-value = {res1_sev['p_value']:.4e} -> {'Reject H0' if res1_sev['significant'] else 'Fail to reject H0'}")

    # ---------------------------------------------------------
    # Hypothesis 2: Risk differences between zip codes
    # ---------------------------------------------------------
    print("\n--- Hypothesis 2: Risk differences between zip codes ---")
    # H0: No difference in Claim Frequency across zip codes
    # Note: PostalCode might have many values, Chi2 is still valid but might be computationally intensive or sparse.
    # Let's try it.
    res2_freq = tester.test_chi2(group_col='PostalCode', target_col='HasClaim')
    results.append(res2_freq)
    print(f"Claim Frequency (Chi2): p-value = {res2_freq['p_value']:.4e} -> {'Reject H0' if res2_freq['significant'] else 'Fail to reject H0'}")
    
    # H0: No difference in Claim Severity across zip codes (ANOVA)
    # Filter out zip codes with too few claims to avoid ANOVA errors
    vc = df_claimants['PostalCode'].value_counts()
    valid_zips = vc[vc > 5].index # At least 5 claims per zip
    df_claimants_zip = df_claimants[df_claimants['PostalCode'].isin(valid_zips)]
    tester_claimants_zip = HypothesisTester(df_claimants_zip)
    
    try:
        res2_sev = tester_claimants_zip.test_anova(group_col='PostalCode', target_col='TotalClaims')
        results.append(res2_sev)
        print(f"Claim Severity (ANOVA): p-value = {res2_sev['p_value']:.4e} -> {'Reject H0' if res2_sev['significant'] else 'Fail to reject H0'}")
    except Exception as e:
        print(f"Claim Severity (ANOVA) skipped due to error: {e}")

    # ---------------------------------------------------------
    # Hypothesis 3: Margin (profit) difference between zip codes
    # ---------------------------------------------------------
    print("\n--- Hypothesis 3: Margin difference between zip codes ---")
    # H0: No difference in Margin across zip codes (ANOVA)
    # Filter zip codes with enough data points
    vc_margin = df['PostalCode'].value_counts()
    valid_zips_margin = vc_margin[vc_margin > 30].index
    df_margin_zip = df[df['PostalCode'].isin(valid_zips_margin)]
    tester_margin = HypothesisTester(df_margin_zip)
    
    try:
        res3 = tester_margin.test_anova(group_col='PostalCode', target_col='Margin')
        results.append(res3)
        print(f"Margin (ANOVA): p-value = {res3['p_value']:.4e} -> {'Reject H0' if res3['significant'] else 'Fail to reject H0'}")
    except Exception as e:
        print(f"Margin (ANOVA) skipped due to error: {e}")

    # ---------------------------------------------------------
    # Hypothesis 4: Risk difference between Women and Men
    # ---------------------------------------------------------
    print("\n--- Hypothesis 4: Risk difference between Women and Men ---")
    # Filter for Gender = Male/Female (exclude Not specified)
    df_gender = df[df['Gender'].isin(['Male', 'Female'])]
    tester_gender = HypothesisTester(df_gender)
    
    # H0: No difference in Claim Frequency between Women and Men
    res4_freq = tester_gender.test_chi2(group_col='Gender', target_col='HasClaim')
    results.append(res4_freq)
    print(f"Claim Frequency (Chi2): p-value = {res4_freq['p_value']:.4e} -> {'Reject H0' if res4_freq['significant'] else 'Fail to reject H0'}")
    
    # H0: No difference in Claim Severity between Women and Men (T-test)
    df_claimants_gender = df_claimants[df_claimants['Gender'].isin(['Male', 'Female'])]
    tester_claimants_gender = HypothesisTester(df_claimants_gender)
    
    res4_sev = tester_claimants_gender.test_t_test(group_col='Gender', target_col='TotalClaims', group_a='Male', group_b='Female')
    results.append(res4_sev)
    print(f"Claim Severity (T-test): p-value = {res4_sev['p_value']:.4e} -> {'Reject H0' if res4_sev['significant'] else 'Fail to reject H0'}")

    # Save results to file
    results_df = pd.DataFrame(results)
    output_path = os.path.abspath(os.path.join(os.path.dirname(__file__), '../reports/hypothesis_testing_results.csv'))
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    results_df.to_csv(output_path, index=False)
    print(f"\nResults saved to {output_path}")

if __name__ == "__main__":
    main()
