import numpy as np

from roots_unity import roots_of_unity
from NIR import compute_NIR, NIRNumericalAlarm
from power_sums import compute_s_hq_from_dict


def sigma_soft_ei_test_I(p_poly, sigma, R, u_plus, max_q=None):
    """Algorithm 1: e/i test for any radius R, R*roots_of_unity(max_q, idx) 7/13/2026
       Algorithm 1 : removing cond2 = np.abs(s_neg_hq) / d > np.power(sigma, -h)
                            + np.power(sigma, -h) / (np.power(sigma, q) - 1.0) 7/14/2026 """
    d = p_poly.getDegree()

    #max_q = 2 ** u_plus # move this line to main(testing_algorithm1_bds.py) 7/27/2026

    NIR_vals = {0: compute_NIR(p_poly, R*roots_of_unity(max_q, 0))}
    num_NIR_evals = 1

    for u in range(0, u_plus+1 ):
        q = 2 ** u
        for g in range(1, q): # SOO: for g in range(1, q, 2):
            idx = g * max_q // q
            NIR_vals[idx] = compute_NIR(p_poly, R*roots_of_unity(max_q, idx))
        num_NIR_evals += q // 2

        for h in range(q):
            s_hq = compute_s_hq_from_dict(p_poly, R, h, q, max_q, NIR_vals)
            #s_neg_hq = compute_s_hq_from_dict(p_poly, R, -h, q, max_q, NIR_vals)

            cond1 = (np.abs(s_hq) / d) > (np.power(sigma, h) / (np.power(sigma, q) - 1.0))

            #cond2 = np.abs(s_neg_hq) / d > np.power(sigma, -h) + np.power(sigma, -h) / (np.power(sigma, q) - 1.0)
            #if cond1 or cond2: # Algorithm 1 prime
            if cond1:
                return 1, max_q, num_NIR_evals

    return 0, max_q, num_NIR_evals
