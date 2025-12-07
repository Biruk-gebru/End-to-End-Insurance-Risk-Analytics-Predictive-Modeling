"""
Basic test file to ensure pytest works correctly.
"""

def test_basic():
    """Test that basic assertions work."""
    assert True


def test_imports():
    """Test that required packages can be imported."""
    try:
        import pandas as pd
        import numpy as np
        import matplotlib.pyplot as plt
        import seaborn as sns
        import sklearn
        assert True
    except ImportError as e:
        assert False, f"Failed to import required package: {e}"
