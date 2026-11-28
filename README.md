# Convergence of elementary cellular automaton Rule 45 under a left-to-right sequential update

[Anthony DeMarco](https://github.com/Questeria)

Take a ring of binary cells whose length is a positive multiple of three. Update the cells one at a time, visiting each site from left to right and repeating the same sweep. Under elementary cellular automaton Rule 45, every starting ring eventually stops changing. Its final configuration is one of the three rotations of the repeating pattern `001`. The paper proves this for every such ring length, resolving the conjecture of Donoso-Leiva, Goles, Ríos-Wilson and Sené. [Read the proof](Rule45-proof.pdf) · [Original conjecture](https://doi.org/10.1016/j.tcs.2026.116250)

## Reproduce the checks

From the repository root, run these commands with Python 3.10 or later. The ring enumeration in `audit_rings.py` needs NumPy. The other two programs use only the Python standard library.

```sh
cd evidence
python -B verify_rule45.py
python -B audit_rings.py
python -B astra_verify.py
```

The first program checks the local identity and enumerates small rings. The second computes exact convergence times and counts how many starting rings reach each final pattern, for lengths 3 through 21 in steps of three. The third independently computes those counts through length 27. Compare your output with the [expected results](evidence/expected-output.txt). The [supplement instructions](evidence/README.txt) describe each check and how to rebuild the paper from its source.

## Research contributions

Anthony DeMarco created MEEP with assistance from Gemini and directed this investigation. MEEP's discovery of a 16-cell memory in HighLife motivated the approach used here. ChatGPT 6.2 Astra developed the Rule 45 proof, wrote verification code and drafted the manuscript. DeMarco read the manuscript and requested independent checks. GPT-6.2 Sol, Claude Fable 5.2 and Gemini 4 Neon provided internal review.

The [v1.0.0 release](https://github.com/Questeria/rule45-sequential-convergence/releases/tag/v1.0.0) contains the paper PDF and the accompanying evidence ZIP. The ZIP includes a SHA-256 manifest for its contents.
