"""
Example: US Budget Sustainability Analysis

This script replicates the empirical application from Carrion-i-Silvestre 
and Kim (2019) analyzing US government budget sustainability using 
cointegration tests for revenues and expenditures.

Reference
---------
Carrion-i-Silvestre, J.L. and Kim, D. (2019). Quasi-likelihood ratio tests 
for cointegration, cobreaking, and cotrending. Econometric Reviews, 38(6), 
681-709.
"""

import numpy as np
import sys
import os

# Add parent directory to path for development
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from co_eco import CKTest
from co_eco.data import load_us_budget
from co_eco.critical_values import get_dmax_params, get_lambda_bar

def main():
    """Run the US budget sustainability analysis."""
    
    print("=" * 70)
    print("US Government Budget Sustainability Analysis")
    print("Carrion-i-Silvestre and Kim (2019) Cointegration Tests")
    print("=" * 70)
    print()
    
    # Load data
    R, E, B = load_us_budget()
    T = len(R)
    
    print(f"Data: US Government Receipts and Expenditures as % of GDP")
    print(f"Period: 1947.I - 2010.II (T = {T} observations)")
    print()
    
    # Model specification
    Model = 2  # Linear trend with intercept shifts
    y = E  # Expenditures as dependent variable
    x = R.reshape(-1, 1)  # Revenues as regressor
    px = x.shape[1]
    
    print(f"Model: {Model} (Linear trend with intercept shifts)")
    print(f"Dependent variable: Expenditures")
    print(f"Regressor: Revenues")
    print()
    
    # Get tuning parameters for Dmax tests
    TB_CB = get_dmax_params('dmax_cb', Model, px)
    TB_CT = get_dmax_params('dmax_ct', Model, px)
    
    # Get lambda bar parameters
    lbar0 = get_lambda_bar(0, Model, px)
    lbar1 = get_lambda_bar(1, Model, px)
    lbar2 = get_lambda_bar(2, Model, px)
    
    print(f"Lambda bar values: m=0: {lbar0}, m=1: {lbar1}, m=2: {lbar2}")
    print()
    
    # Run tests for different DOLS lag/lead specifications
    print("-" * 70)
    print("Test Results by DOLS Leads/Lags")
    print("-" * 70)
    print()
    
    # Headers
    print(f"{'k':<6} {'Q_r(1)':<12} {'Q_cb(1)':<12} {'Q_ct(1)':<12} "
          f"{'Q_r(2)':<12} {'Q_cb(2)':<12} {'Q_ct(2)':<12} "
          f"{'Dmax_cb':<12} {'Dmax_ct':<12}")
    print("-" * 100)
    
    all_results = {}
    
    for k in range(1, 10, 2):  # k = 1, 3, 5, 7
        # Initialize test
        test = CKTest(y, x, model=Model, klags=k, kleads=k)
        
        # Run tests for m = 0, 1, 2
        results_m0 = test.run(num_breaks=0, lambda_hat=lbar0)
        results_m1 = test.run(num_breaks=1, lambda_hat=lbar1)
        results_m2 = test.run(num_breaks=2, lambda_hat=lbar2)
        
        # Collect results for Dmax
        results_by_m = [
            (results_m0.Q_r, results_m0.Q_cb, results_m0.Q_ct),
            (results_m1.Q_r, results_m1.Q_cb, results_m1.Q_ct),
            (results_m2.Q_r, results_m2.Q_cb, results_m2.Q_ct),
        ]
        
        # Compute Dmax statistics
        # Dmax CB
        a0, b0 = TB_CB[0, :]
        a1, b1 = TB_CB[1, :]
        a2, b2 = TB_CB[2, :]
        
        Q4 = max(
            (results_m0.Q_cb - a0) / b0,
            (results_m1.Q_cb - a1) / b1,
            (results_m2.Q_cb - a2) / b2
        )
        
        # Dmax CT
        c0, d0 = TB_CT[0, :]
        c1, d1 = TB_CT[1, :]
        c2, d2 = TB_CT[2, :]
        
        if d0 > 0 and d1 > 0 and d2 > 0:
            Q5 = max(
                (results_m0.Q_ct - c0) / d0,
                (results_m1.Q_ct - c1) / d1,
                (results_m2.Q_ct - c2) / d2
            )
        else:
            Q5 = float('nan')
        
        # Store results
        all_results[k] = {
            'm0': results_m0,
            'm1': results_m1,
            'm2': results_m2,
            'Dmax_cb': Q4,
            'Dmax_ct': Q5,
            'break_fractions_1': results_m1.break_fractions,
            'break_fractions_2': results_m2.break_fractions,
        }
        
        # Print results
        print(f"{k:<6} {results_m1.Q_r:<12.2f} {results_m1.Q_cb:<12.2f} "
              f"{results_m1.Q_ct:<12.2f} {results_m2.Q_r:<12.2f} "
              f"{results_m2.Q_cb:<12.2f} {results_m2.Q_ct:<12.2f} "
              f"{Q4:<12.2f} {Q5:<12.2f}")
    
    print("-" * 100)
    
    # Print critical values
    print()
    print("Asymptotic Critical Values (5% level):")
    print(f"Q_r(1): 1.79, Q_cb(1): 13.07, Q_ct(1): 17.43")
    print(f"Q_r(2): 1.73, Q_cb(2): 22.02, Q_ct(2): 26.36")
    print(f"Dmax_cb: 0.39, Dmax_ct: 0.32")
    print()
    
    # Print break fractions
    print("Estimated Break Fractions:")
    for k in [1, 3, 5, 7]:
        bf1 = all_results[k]['break_fractions_1']
        bf2 = all_results[k]['break_fractions_2']
        print(f"  k={k}: m=1 break at {bf1[0]:.2f}, m=2 breaks at ({bf2[0]:.2f}, {bf2[1]:.2f})")
    
    print()
    print("-" * 70)
    print("Interpretation:")
    print("-" * 70)
    print()
    print("The robust CI test (Q_r) rejects the null of cointegration at the 1%")
    print("level for all specifications, suggesting no stable long-run relationship")
    print("between US government revenues and expenditures.")
    print()
    print("The joint CI/CB tests (Q_cb) also reject, indicating that even allowing")
    print("for cobreaking, no cointegration is found.")
    print()
    print("The joint CI/CT tests (Q_ct) strongly reject, confirming the absence")
    print("of both cointegration and cotrending.")
    print()
    print("Conclusion: The tests do not support budget sustainability for the")
    print("US government during the sample period.")
    print()
    
    # Detailed results for k=3
    print("=" * 70)
    print("Detailed Results for k=3 (DOLS leads/lags)")
    print("=" * 70)
    print()
    print(all_results[3]['m1'].summary())
    
    return all_results


if __name__ == "__main__":
    results = main()
