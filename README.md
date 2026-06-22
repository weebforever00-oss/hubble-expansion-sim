# 🌌 Hubble Expansion Simulator

Measure the expansion rate of the universe from galaxy redshift data using Hubble's Law.

## Hubble's Law

**v = H₀ × d**

The recession velocity of a galaxy is proportional to its distance. This was the first evidence that the universe is expanding.

## Features

- Real galaxy catalog with measured distances and velocities
- **Least-squares fit** of the Hubble constant from observational data
- Age of universe estimation from H₀
- Redshift ↔ velocity conversion (relativistic)
- Distance ladder calculations

## Quick Start

```bash
python hubble.py
```

## Galaxy Data

The catalog includes 20 galaxies from nearby (Andromeda, blueshifted) to cosmological distances (GN-z11 at z≈11), spanning the full range of observable expansion.

## Key Results

| Parameter | Measured |
|-----------|----------|
| H₀ | ~70 km/s/Mpc |
| Age | ~14 billion years |
| Nearby galaxies | Andromeda blueshifted (approaching) |
| Distant galaxies | All redshifted (receding) |

## Why Andromeda is Blueshifted

Hubble's Law applies on large scales. Nearby galaxies can have peculiar velocities that overcome cosmic expansion. Andromeda is gravitationally bound to us and approaching at 301 km/s.

## License

MIT
