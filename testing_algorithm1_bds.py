import pandas as pd
#from math import ceil, floor, log, log2
from generate_roots_bds import generate_roots_with_isolation
from polynomial_init import initPolyByRoots
from algorithm1 import *
from analysis import *


# SETTINGS for Algorithm 1 with any u values : 7/27/2026-7/28/2026

RT_LOWER_BOUND = 0.0 #1e-14
RT_UPPER_BOUND = 1e14


unit_c = 0
unit_r = 1

#d_vals = [0,1,3]
#d_vals = [640,1280,2560]
#d_vals = [6400, 12800, 25600]
d_vals = [6400]
sigma_vals = [1.4]

num_tests = 100

"""def q_fcn(d, sigma):
    return int(log(d, sigma)) + 1

def u_fcn(d, sigma):
    return ceil(log2(q_fcn(d, sigma)))
"""

#------------------------------



results_list = []

for deg in d_vals:

    #m_vals = [0, 1, 2, 3, 4, 5, 10, 20, 50, 100, deg // 16, deg // 8, deg // 4, deg // 2, 3 * deg // 4, deg - 1, deg]
    #m_vals = [0, 1, 2, 3, 4, 5, deg // 8, deg // 4, deg // 2, 3 * deg // 4, deg - 1, deg]
    m_vals=[1, deg - 1, deg]

    for sigma in sigma_vals:
        isolation = 1.00001

        #print(f"Testing degree d={deg} with sigma={sigma}, isolation(theta)={isolation}: fl(log_sigma(d)) = {DEFAULT_Q if sigma == 1 else q_fcn(deg, sigma)}" )

        """if sigma == 1:
            u = floor(log2(DEFAULT_Q))
            max_q = DEFAULT_Q
        else:
            u = u_fcn(deg, sigma) # Upper bound of u
            max_q = q_fcn(deg, sigma)"""
        u = 5
        max_q = 2 ** u

        #print(f"Results for sigma-soft EI test I : d={deg}, sigma={sigma}, theta={isolation}")
        print(f"\nTesting for sigma-soft EI test I : d={deg}, m_vals={m_vals}, the value of u={u}")


        print(f"\t\t\t\t\t : m>0, m-1 roots are inside the disk : D(c={0.0}, r={1/isolation:.5})")
        print(f"\t\t\t\t\t : 1 root is on the boundary circle: C(c={0.0}, r={1 / isolation:.5})")
        print(f"\t\t\t\t\t : d-m>0, d-m-1 roots are outside the disk : A({0.0}, r={1* isolation:.5},R={RT_UPPER_BOUND:.1e})")
        print(f"\t\t\t\t\t : 1 root is on (the boundary of) the circle: C(c={0.0}, r={np.sqrt(2):.5})")

        res_excl = {m: 0 for m in m_vals}
        max_numNIRevals = {m: 0 for m in m_vals}   # max per m across num_tests
        numNIRevals_all = {m: [] for m in m_vals}  # retain all trial counts per m

        for m in m_vals:
            for trial in range(num_tests):
                int_rts, ext_rts = generate_roots_with_isolation(deg, m, c=unit_c, R=unit_r, isolation=isolation)
                p = initPolyByRoots(internal_rts=int_rts, external_rts=ext_rts)  # ----- Black-Box Polynomial

                try:
                    OUT, q, num_NIR_evals = sigma_soft_ei_test_I(p, sigma=sigma, R=unit_r, u_plus=u, max_q=max_q)

                except NIRNumericalAlarm as e:
                    print(f"[ALARM] {e}")
                    continue
                # Append record to list
                results_list.append(
                    {
                        "test_type": "I",
                        "d": deg,
                        "m": m,
                        "sigma": sigma,
                        "isolation": isolation,
                        "result": OUT,
                        "q": q,
                        "num_NIR_evals": num_NIR_evals,
                    }
                )
                if OUT == 0:
                    res_excl[m] += 1
        print("Exclusion counts by m:")
        for m in m_vals:
            print(f"m={m}: {res_excl[m]} out of {num_tests}")
        print("")

# Create the DataFrame
results_df = pd.DataFrame(results_list)
print(analyze_results(results_df))