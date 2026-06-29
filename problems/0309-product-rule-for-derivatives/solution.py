import numpy as np

def product_rule_derivative(f_coeffs: list, g_coeffs: list) -> list:
    """
    Compute the derivative of the product of two polynomials.
    
    Args:
        f_coeffs: Coefficients of polynomial f, where f_coeffs[i] is the coefficient of x^i
        g_coeffs: Coefficients of polynomial g, where g_coeffs[i] is the coefficient of x^i
    
    Returns:
        Coefficients of (f*g)' as a list of floats rounded to 4 decimal places
    """
    # Your code here
    f_coeffs = np.array(f_coeffs[::-1], dtype = float)
    g_coeffs = np.array(g_coeffs[::-1], dtype = float)

    def der(arr):
        return np.polyder(arr)

    term1 = np.polymul(der(f_coeffs), g_coeffs)
    term2 = np.polymul(der(g_coeffs), f_coeffs)

    return (np.polyadd(term1, term2)[::-1]).tolist()

    







