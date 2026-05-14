# eng_conversions/__init__.py

def kn_to_n(kn):
    """Converts KiloNewtons to Newtons."""
    return kn * 1000

def mpa_to_kpa(mpa):
    """Converts MegaPascals to KiloPascals."""
    return mpa * 1000

def mm_to_m(mm):
    """Converts Millimeters to Meters."""
    return mm / 1000

def calculate_udl_total(load_kn_per_m, span_m):
    """Calculates total load from a Uniformly Distributed Load."""
    return load_kn_per_m * span_m