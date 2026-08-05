def safe_pow(base, exponent):
    """
    Custom power function.
    Returns 0 when both base and exponent are 0.
    """
    if base == 0 and exponent == 0:
        return 0
    return base ** exponent