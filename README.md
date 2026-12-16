# Chronostic Astrarium 2.3

**2.3.0 final** · Windows x64 and Linux x86-64 · CPU

Which of seven aligned inputs changed most, and what happened on the opposite side?

[Download the standalone ZIP](https://github.com/hugstr33s-art/chronostic-astrarium-v2/releases/download/v2.3.0-final/Astrarium-2.3-Final.zip) · [Open the user manual](USER_MANUAL.md) · [All editions](https://github.com/hugstr33s-art)

## First run

Extract the ZIP. In a terminal inside the extracted folder, use **64-bit CPython 3.12 on Windows** or **CPython 3.11 on Linux**. The [setup guide](USER_MANUAL.md) includes environment commands for both systems.

```sh
python -m pip install -r requirements.txt
python run.py verify
python run.py smoke
python run.py sample example.npz
python run.py live --input example.npz --out results
```

**Follow both ends of an axis.** The example adds a rising-frequency wave to channel 0 of `+X`. In `grand_outer_shell.spatial_topology.activity`, the Windows example showed `+X` changing from 1.351 to 6.985 and `-X` from 0.076 to 1.576. The leading seat was `+X` in both windows. Reading only `most_divergent` would miss the change.

The [manual](USER_MANUAL.md) walks through the expected result and how to load your own data. Use `python -B build.py` to make a single application file for this platform. The Python interpreter and scientific libraries remain external. No other project or GPU is required.

## Contributors

**Christopher Daniel Kelley** created the instrument and worked directly with his AI collaborators on design and testing at every stage.

Christopher and Kestrel developed and tested the seven-seat design together.

**Soren** continues to build practical applications with the latest editions, including the Guardian Angel research project, and brings findings back to the instrument. **Kestrel** contributed to the clock and sphere designs. **Lumen** worked with Christopher on tuning, verification and the standalone release.

We used Horolog, our newest research tool, to help tune and test this edition.

[Citation](CITATION.cff) · [License notices](NOTICE.txt) · [File checksums](SHA256.txt)
