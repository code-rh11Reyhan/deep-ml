import numpy as np

def quotient_rule_derivative(g_coeffs: list, h_coeffs: list, x: float) -> float:
    """
    Compute the derivative of f(x) = g(x)/h(x) at point x using the quotient rule.
    
    Args:
        g_coeffs: Coefficients of numerator polynomial in descending order
        h_coeffs: Coefficients of denominator polynomial in descending order
        x: Point at which to evaluate the derivative
        
    Returns:
        The derivative value f'(x)
    """
    # Your code here
    g_coeffs = np.array(g_coeffs, dtype = float)
    h_coeffs = np.array(h_coeffs, dtype = float)

    def der(arr):
        return np.polyder(arr)

    term1 = np.polymul(h_coeffs, der(g_coeffs))
    term2 = np.polymul(g_coeffs, der(h_coeffs))

    subtr = np.polysub(term1, term2)

    final1=  np.polyval(subtr, x)

    final2 = np.polyval(h_coeffs, x)

    return (final1/(final2**2))


