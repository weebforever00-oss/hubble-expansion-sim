#!/usr/bin/env python3
"""
Hubble Expansion Simulator
===========================
Implements Hubble's Law (v = H₀d) to measure the expansion
rate of the universe from galaxy redshift observations.
"""

import math
import random

# Speed of light
C = 299792.458  # km/s

# Hubble constant (accepted value ~70 km/s/Mpc, WMAP/Planck ~67.4)
H0_ACCEPTED = 70.0  # km/s/Mpc

# Real galaxy data subset (approximate)
# Galaxy name, distance (Mpc), observed recession velocity (km/s)
GALAXY_CATALOG = [
    ("Andromeda (M31)",       0.78,   -301),     # blueshift — approaching us!
    ("Triangulum (M33)",      0.85,    -180),
    ("NGC 6822",              0.50,    -57),
    ("M81 Group",             3.6,     122),
    ("Centaurus A",           3.8,     547),
    ("M87 (Virgo A)",         16.4,    1284),
    ("Sombrero (M104)",       9.55,    1024),
    ("Whirlpool (M51)",       7.6,     463),
    ("NGC 4631",              7.4,     606),
    ("NGC 2903",              8.9,     556),
    ("M101",                  6.4,     241),
    ("NGC 1300",              19.0,    1524),
    ("NGC 1365",              18.0,    1594),
    ("Fornax Cluster",        19.0,    1354),
    ("Coma Cluster",          99.0,    6800),
    ("Hydra Cluster",        130.0,   12100),
    ("Shapley Supercluster", 200.0,   14400),
    ("CL 0024+1654",         470.0,   32000),
    ("Hubble Deep Field",   1000.0,   67000),
    ("GN-z11",             9600.0,  295000),   # one of most distant known
]


def redshift_to_velocity(redshift):
    """Convert redshift z to recession velocity.
    
    Non-relativistic: v = cz
    Relativistic: v = c × ((1+z)²-1) / ((1+z)²+1)
    """
    if redshift < 0.1:
        return C * redshift
    return C * ((1 + redshift)**2 - 1) / ((1 + redshift)**2 + 1)


def velocity_to_distance(velocity, hubble_const):
    """Hubble's Law: d = v / H₀."""
    if hubble_const <= 0:
        return float('inf')
    return velocity / hubble_const


def fit_hubble_constant(galaxies):
    """Fit H₀ using least squares regression on v = H₀d.
    
    H₀ = Σ(vd) / Σ(d²)
    """
    sum_vd = 0
    sum_d2 = 0
    for name, dist, vel in galaxies:
        if vel > 0:  # exclude blueshifted galaxies
            sum_vd += vel * dist
            sum_d2 += dist * dist
    
    if sum_d2 == 0:
        return 0
    return sum_vd / sum_d2


def age_of_universe(hubble_const):
    """Estimate age: t = 1/H₀ (simplified, ignoring acceleration).
    
    Convert H₀ from km/s/Mpc to 1/s:
    1 Mpc = 3.086e19 km
    """
    mpc_km = 3.086e19
    h0_si = hubble_const / mpc_km  # 1/s
    age_seconds = 1 / h0_si
    age_years = age_seconds / (365.25 * 24 * 3600)
    age_gyrs = age_years / 1e9
    return age_gyrs


def residuals(galaxies, hubble_const):
    """Calculate fit residuals."""
    residuals = []
    for name, dist, vel in galaxies:
        if vel > 0:
            predicted = hubble_const * dist
            residual = vel - predicted
            residuals.append((name, dist, vel, predicted, residual))
    return residuals


def main():
    print("=" * 60)
    print("HUBBLE EXPANSION SIMULATOR")
    print("v = H₀ × d")
    print("=" * 60)
    
    # Fit Hubble constant
    H0_measured = fit_hubble_constant(GALAXY_CATALOG)
    print(f"\n📊 Measured Hubble Constant: H₀ = {H0_measured:.2f} km/s/Mpc")
    print(f"   Accepted value (Planck):  H₀ = {H0_ACCEPTED:.2f} km/s/Mpc")
    print(f"   Error: {abs(H0_measured - H0_ACCEPTED) / H0_ACCEPTED * 100:.1f}%")
    
    # Age estimate
    age = age_of_universe(H0_measured)
    print(f"\n⏱️  Estimated age of universe: {age:.2f} billion years")
    print(f"   (Simplified — actual ~13.8 Gyr due to acceleration)")
    
    # Galaxy table
    print(f"\n🌌 Galaxy Catalog:")
    print("-" * 75)
    print(f"  {'Galaxy':<25s} {'Dist (Mpc)':>10s} {'v_obs (km/s)':>12s} {'v_pred':>10s} {'Residual':>10s}")
    print("-" * 75)
    
    for name, dist, vel in GALAXY_CATALOG:
        if vel > 0:
            predicted = H0_measured * dist
            resid = vel - predicted
            print(f"  {name:<25s} {dist:10.1f} {vel:12.0f} {predicted:10.0f} {resid:+10.0f}")
        else:
            print(f"  {name:<25s} {dist:10.1f} {vel:12.0f} {'BLUESHIFT':>10s}")
    
    # Distance ladder
    print(f"\n📏 Distance Estimation Examples:")
    print("-" * 50)
    for v in [500, 5000, 50000, 100000, 200000]:
        d = velocity_to_distance(v, H0_measured)
        z = v / C if v < C * 0.1 else None
        print(f"  v = {v:>7d} km/s → d = {d:>8.1f} Mpc", end="")
        if z:
            print(f" (z ≈ {z:.4f})")
        else:
            print()
    
    # Key insight
    print(f"\n🔑 Hubble's Key Insight:")
    print(f"   EVERY galaxy beyond ~20 Mpc is moving AWAY from us.")
    print(f"   The farther away, the FASTER it recedes.")
    print(f"   This means SPACE ITSELF is expanding.")
    print(f"   Not galaxies moving through space — space stretching!")
    print(f"\n   H₀ = {H0_measured:.1f} km/s/Mpc means:")
    print(f"   Every Mpc of space expands by {H0_measured:.1f} km/s.")
    print(f"   A galaxy 100 Mpc away recedes at {H0_measured*100:.0f} km/s.")


if __name__ == "__main__":
    main()
