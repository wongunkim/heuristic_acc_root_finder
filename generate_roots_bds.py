import numpy as np

RT_LOWER_BOUND = 0.0 # 1e-14
RT_UPPER_BOUND = 1e14

"""
WE CHANGE INPUT SLIGHTLY (7/28/2026):
NAMELY,  WE REPLACE 
(I) ONE OF THE mu RANDOM ROOTS (IF mu>0, of course), 
SAY, z_{1 RANDOM}, WITH z_1=1/1.0001 AND 
(II) ONE OF THE d-mu RANDOM ROOTS (IF d-mu>0, of course), 
SAY, z_{d RANDOM}, WITH z_d= - sqrt 2. 

ACTUALLY, WE MAY CHOOSE ANY z_1 WITH |z_1|=1/1.0001 AND 
ANY z_d WITH |z_d|= - sqrt 2."""

def generate_roots_with_isolation(d, m, c=0, R=1, isolation=1, return_r_d=False):

    internal_rts, external_rts = [], []
    r_d = None

    if m > 0:
        angs = list(np.random.uniform(0, 2 * np.pi, m-1))
        radii = list(np.random.uniform(RT_LOWER_BOUND, R / isolation, m-1))
        internal_rts = [c + radii[i] * np.exp(1j * angs[i]) for i in range(m-1)]
        internal_rts.append( (R / isolation) * np.exp(1j * np.random.uniform(0, 2 * np.pi, 1)))
        if return_r_d:
            r_d = min(radii)



    if m < d:
        angs = list(np.random.uniform(0, 2 * np.pi, d - m-1))
        radii = list(np.random.uniform(R * isolation, RT_UPPER_BOUND, d - m-1))
        external_rts = [c + radii[i] * np.exp(1j * angs[i]) for i in range(d - m-1)]
        external_rts.append((np.sqrt(2)) * np.exp(1j * np.random.uniform(0, 2 * np.pi, 1)))
        if return_r_d and r_d is None:
            r_d = min(radii)

    if return_r_d:
        return internal_rts, external_rts, r_d

    return internal_rts, external_rts