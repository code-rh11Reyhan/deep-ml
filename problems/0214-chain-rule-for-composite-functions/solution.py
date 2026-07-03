import numpy as np

def compute_chain_rule_gradient(functions: list[str], x: float) -> float:
    """
    Compute derivative of composite functions using chain rule.

    Args:
        functions: List of function names (applied right to left)
                  Available: 'square', 'sin', 'exp', 'log'
        x: Point at which to evaluate derivative

    Returns:
        Derivative value at x

    Example:
        ['sin', 'square'] represents sin(x²)
        ['exp', 'sin', 'square'] represents exp(sin(x²))
    """

    value = x
    values = [x]

    # Forward pass: compute intermediate values
    for func in reversed(functions):
        if func == "square":
            value = value ** 2
        elif func == "sin":
            value = np.sin(value)
        elif func == "exp":
            value = np.exp(value)
        elif func == "log":
            value = np.log(value)
        else:
            raise ValueError(f"Unknown function: {func}")
        values.append(value)

    # Backward pass: apply chain rule
    derivative = 1.0

    for i, func in enumerate(functions):
        inp = values[-(i + 2)]

        if func == "square":
            derivative *= 2 * inp
        elif func == "sin":
            derivative *= np.cos(inp)
        elif func == "exp":
            derivative *= np.exp(inp)
        elif func == "log":
            derivative *= 1 / inp

    return derivative