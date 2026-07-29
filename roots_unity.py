import numpy as np

def roots_of_unity(q, i):
    """

    :param q: q the number of pounts roots of unit
    :param i: g=0,1,2,...q-1 in the sum
    :return: q-th root of unity with g-th sum
    """
    return np.exp(2j * np.pi * i / q)