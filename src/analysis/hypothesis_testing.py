import pandas as pd
import numpy as np
from scipy import stats
import logging

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

class HypothesisTester:
    """
    Class to perform A/B hypothesis testing.
    """
    def __init__(self, df: pd.DataFrame):
        """
        Initialize with DataFrame.
        
        Args:
            df (pd.DataFrame): Input DataFrame containing the data.
        """
        self.df = df.copy()

    def test_chi2(self, group_col: str, target_col: str):
        """
        Perform Chi-squared test of independence for categorical variables.
        Useful for testing Claim Frequency (Binary) differences across groups.
        
        Args:
            group_col (str): The column defining the groups (e.g., Province, Gender).
            target_col (str): The binary target column (e.g., HasClaim).
            
        Returns:
            dict: Test results including chi2 stat, p-value, degrees of freedom, and expected frequencies.
        """
        logging.info(f"Performing Chi-squared test for {group_col} vs {target_col}...")
        try:
            contingency_table = pd.crosstab(self.df[group_col], self.df[target_col])
            chi2, p, dof, expected = stats.chi2_contingency(contingency_table)
            
            result = {
                'test': 'Chi-squared',
                'group_col': group_col,
                'target_col': target_col,
                'stat': chi2,
                'p_value': p,
                'dof': dof,
                'significant': p < 0.05
            }
            logging.info(f"Chi-squared result: p-value={p}")
            return result
        except Exception as e:
            logging.error(f"Error in Chi-squared test: {e}")
            raise e

    def test_t_test(self, group_col: str, target_col: str, group_a: str, group_b: str):
        """
        Perform independent T-test for numerical variables between two groups.
        Useful for testing Margin or Severity differences between two specific groups.
        
        Args:
            group_col (str): The column defining the groups.
            target_col (str): The numerical target column.
            group_a (str): Value identifying group A.
            group_b (str): Value identifying group B.
            
        Returns:
            dict: Test results including t-stat and p-value.
        """
        logging.info(f"Performing T-test for {target_col} between {group_a} and {group_b} in {group_col}...")
        try:
            sample_a = self.df[self.df[group_col] == group_a][target_col]
            sample_b = self.df[self.df[group_col] == group_b][target_col]
            
            t_stat, p = stats.ttest_ind(sample_a, sample_b, equal_var=False) # Welch's t-test
            
            result = {
                'test': 'T-test',
                'group_col': group_col,
                'target_col': target_col,
                'group_a': group_a,
                'group_b': group_b,
                'stat': t_stat,
                'p_value': p,
                'significant': p < 0.05
            }
            logging.info(f"T-test result: p-value={p}")
            return result
        except Exception as e:
            logging.error(f"Error in T-test: {e}")
            raise e

    def test_anova(self, group_col: str, target_col: str):
        """
        Perform One-way ANOVA for numerical variables across multiple groups.
        Useful for testing Margin or Severity differences across multiple Provinces or ZipCodes.
        
        Args:
            group_col (str): The column defining the groups.
            target_col (str): The numerical target column.
            
        Returns:
            dict: Test results including F-stat and p-value.
        """
        logging.info(f"Performing ANOVA for {target_col} across {group_col}...")
        try:
            groups = [group[target_col].values for name, group in self.df.groupby(group_col)]
            
            # ANOVA requires at least two groups
            if len(groups) < 2:
                raise ValueError("ANOVA requires at least two groups.")

            f_stat, p = stats.f_oneway(*groups)
            
            result = {
                'test': 'ANOVA',
                'group_col': group_col,
                'target_col': target_col,
                'stat': f_stat,
                'p_value': p,
                'significant': p < 0.05
            }
            logging.info(f"ANOVA result: p-value={p}")
            return result
        except Exception as e:
            logging.error(f"Error in ANOVA test: {e}")
            raise e
