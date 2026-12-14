# Chronostic Astrarium v2.3.0 (7-Sphere Hepta-Sphere, 84 Clocks)

**Public Sealed Compiled Binary Release** — Pure **v2.3.0** (completely separated from legacy v1.5.2).

Compiled with Nuitka into native C extension binaries for faster execution and zero-dependency portability (`numpy` + `scipy` only):
- **Linux (x86_64, Python 3.11):** `binaries/linux-py311/` (`astrarium_v2.cpython-311-x86_64-linux-gnu.so`, `watchmaker_v92_core.cpython-311-x86_64-linux-gnu.so`)
- **Windows (x64, Python 3.12):** `binaries/windows-py312/` (`astrarium_v2.cp312-win_amd64.pyd`, `watchmaker_v92_core.cp312-win_amd64.pyd`)

## Quickstart
```bash
git clone https://github.com/hugstr33s-art/chronostic-astrarium-v2.git
cd chronostic-astrarium-v2
pip install -r requirements.txt
python quickstart_verify.py
```

`quickstart_verify.py` automatically detects your OS and loads the compiled `.so` (Linux py311) or `.pyd` (Windows py312) binary.

## Documentation & Related Repositories
- **v2.3.0 User Manual:** [`docs/Astrarium_v2_USER_MANUAL.md`](docs/Astrarium_v2_USER_MANUAL.md)
- **Guardian-Angel v1.0.0 Biomedical Research Suite (2-Tier Meta-Supervisor, Perinatal/NICU, Night-Watch, Heart-Watch, Breath-Watch, Sepsis-Watch):** https://github.com/hugstr33s-art/guardian-angel
- **Open-Source Watchmaker v9.2 Core:** https://github.com/hugstr33s-art/watchmaker-time-irreversibility

## Research Prototype Notice
Chronostic Astrarium v2.3.0 is strictly a mathematical research prototype — not a clinical or medical device.

**Authors / Credits:** Christopher Daniel Kelley, Soren, and Kestrel.
