class NIRNumericalAlarm(RuntimeError):
      #print("Overflow")
    pass

def compute_NIR(p_poly, x, rev=False):
    roots = p_poly.getRoots()
    # If the polynomial is given by the roots, use the identity
    if roots is not None:
        nir=0.0
        if not rev:
            for z in roots:
                den = x - z
                if den == 0.0: raise ValueError("Pole collision: evaluation point matches root exactly.")
                nir += 1.0 / den
        else:
            for z in roots:
                den = z * x - 1.0
                if den == 0.0: raise ValueError("Reverse pole collision.")
                nir += z / den
        return nir

    # If the polynomial is given by the coefficients, use the Newton Inverse
    p_val, dp_val = p_poly.eval2(x, rev=rev)
    if p_val == 0: raise ValueError("Cannot compute NIR at a root.")
    return dp_val / p_val

