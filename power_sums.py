from roots_unity import *
from NIR import *

def compute_s_hq(p_poly, R, h=0, q=1, NIR_vals=None, rev=False):
    """For any radius R"""
    if NIR_vals is None or len(NIR_vals) != q:
        NIR_vals = [compute_NIR(p_poly, R*roots_of_unity(q, g), rev=rev) for g in range(q)]
    tmp_sum = np.sum([R*roots_of_unity(q, g * (h + 1)) * NIR_vals[g] for g in range(q)])
    return tmp_sum / q



def compute_s_hq_from_dict(p_poly, R, h, q, denom_q, NIR_vals_dict):
    """For any radius R"""
    eff_q = denom_q // q
    tmp_sum = np.sum([R*roots_of_unity(q, (g // eff_q) * (h + 1)) * NIR_vals_dict[g]
                 for g in range(denom_q) if g % eff_q == 0])
    return tmp_sum / q