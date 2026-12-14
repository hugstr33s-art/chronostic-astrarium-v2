#!/usr/bin/env python3
"""
quickstart_verify.py — Standalone Verification for Chronostic Astrarium v2.3.0 (7-Sphere Hepta-Sphere = 84 Clocks)
Works automatically with compiled sealed binaries (Linux py311 .so / Windows py312 .pyd) or source.
"""
import os
import sys
import time
import numpy as np

# Auto-detect platform sealed binary folder when present
_HERE = os.path.dirname(os.path.abspath(__file__))
_BIN_CANDIDATES = [
    os.path.join(_HERE, "binaries", "windows-py312" if sys.platform.startswith("win") else "linux-py311"),
    _HERE,
]
for _cand in _BIN_CANDIDATES:
    if os.path.isdir(_cand) and _cand not in sys.path:
        sys.path.insert(0, _cand)

import astrarium_v2
from astrarium_v2 import AstrariumV2

def main():
    t0 = time.perf_counter()
    print(f"=== Chronostic Astrarium v2.3.0 (7-Sphere Centered Octahedron = 84 Clocks) ===")
    print(f"Loaded module: {os.path.basename(astrarium_v2.__file__)}")
    rng = np.random.default_rng(1001)
    t = np.linspace(0, 1, 200)[:, None]
    ch = np.arange(8)[None, :]
    c = lambda: rng.normal(0, 1.0, size=(200, 8))
    saw = np.sin(10 * np.pi * t - 0.6 * ch) + 0.5 * np.sin(20 * np.pi * t - 1.2 * ch) + 0.1 * c()

    v2 = AstrariumV2()
    print("Init:", v2.set_baselines({n: [c(), c()] for n in v2.sphere_names}))
    v2.step({n: c() for n in v2.sphere_names}, label="warm")
    r_core = v2.step({n: (saw if n == "Core" else c()) for n in v2.sphere_names}, label="Core_Shock")
    r_px   = v2.step({n: (saw if n == "+X" else c()) for n in v2.sphere_names}, label="PlusX_Attack")
    print(f"  Core Shock : {r_core['grand_verdict']} | radial={r_core['grand_outer_shell']['hepta_geometry']['radial_gradient_core_minus_sat']}")
    print(f"  +X Attack  : {r_px['grand_verdict']} | dipole={r_px['grand_outer_shell']['hepta_geometry']['dipole_xyz']}")
    print(f"Chronostic Astrarium v2.3.0 verification COMPLETE in {time.perf_counter() - t0:.2f}s!")

if __name__ == "__main__":
    main()
