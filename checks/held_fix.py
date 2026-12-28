# The "held fix": phone must be normalized to 11 digits before paying.
def normalize_phone(p):
    d = "".join(c for c in p if c.isdigit())
    if len(d) == 10:
        d = "0" + d
    return d
