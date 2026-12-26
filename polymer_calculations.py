"""Polymer/rubber engineering calculators. Examples: NR/EPDM fender project data."""

def phr_to_grams(formulation_phr: dict, rubber_grams: float = 100.0) -> dict:
    """Convert phr recipe to grams for a batch with `rubber_grams` total rubber."""
    return {k: round(v * rubber_grams / 100.0, 3) for k, v in formulation_phr.items()}

def tensile_strength(peak_load_n: float, width_mm: float, thickness_mm: float) -> float:
    """ASTM D412 tensile strength in MPa (N/mm^2)."""
    return peak_load_n / (width_mm * thickness_mm)

def tear_strength(peak_load_n: float, thickness_mm: float) -> float:
    """ASTM D624 tear strength in N/mm."""
    return peak_load_n / thickness_mm

def retention(aged: float, unaged: float) -> float:
    """Property retention % after ageing."""
    return 100.0 * aged / unaged

def cure_rate_index(ts2_min: float, t90_min: float) -> float:
    """MDR cure rate index (per minute)."""
    return 100.0 / (t90_min - ts2_min)

def reversion(mh: float, m_final: float) -> float:
    """MDR reversion % from maximum to final torque."""
    return 100.0 * (mh - m_final) / mh

if __name__ == "__main__":
    recipe = {"NR": 80, "EPDM": 20, "N330": 50, "Oil": 5, "ZnO": 5, "Stearic": 2,
              "6PPD": 1.5, "Waxes": 2.5, "CBS": 1.0, "Sulphur": 2.0}
    print("Batch for 500 g rubber:", phr_to_grams(recipe, 500))
    print(f"Tensile specimen 1: {tensile_strength(217, 6.0, 2.034):.2f} MPa")
    print(f"Tear specimen: {tear_strength(104, 2.010):.2f} N/mm")
    print(f"Tensile retention: {retention(16.38, 17.09):.1f}%")
    print(f"Tear retention: {retention(60.4, 66.3):.1f}%")
    print(f"CRI: {cure_rate_index(1.56, 4.41):.1f} /min")
    print(f"Reversion: {reversion(18.82, 16.91):.1f}%")
