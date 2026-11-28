Convergence of elementary cellular automaton Rule 45 under a left-to-right sequential update
Anthony DeMarco

The accompanying Rule45-proof.pdf contains the theorem, proof and tables.
The paper treats rings of length 3m for m >= 1 with sites updated in
increasing numerical order and with periodic boundaries.

Files
  manuscript.typ        Editable, single-file typesetting source
  verify_rule45.py      Local identity, literal small-ring audit and order controls
  audit_rings.py        Exhaustive sweep maps for the seven tabulated sizes
  astra_verify.py       Reconstructs the proof certificate and counts inverse images
  independent-checks.txt  Independent finite counts and an alternative lemma proof
  expected-output.txt   Expected console output of the three commands below
  SHA256SUMS            SHA-256 digests of all other files in this archive

Reproduce the computations in this directory with Python 3.10 or later.
Only audit_rings.py needs NumPy. The other two programs use the Python
standard library. Keep manuscript.typ beside astra_verify.py for table
comparisons. All three run locally.

  python -B verify_rule45.py
  python -B audit_rings.py
  python -B astra_verify.py

The first verifier enumerates the 16 admissible five-bit words in equation
(3), checks the eight rule entries, and follows every initial configuration
at n = 3, 6, 9 and 12. It also checks both negative controls and the example.

The second program builds every one-sweep successor in physical site
coordinates. With bit i representing site i, phase j has ones at sites
congruent to j modulo three. It applies the successor map to all starting
states until every image is fixed. The iteration count at that first point
is the exact maximum first hitting time. The largest calculation uses
2,097,152 states. The seven runs cover 2,396,744 initial states in total.

The third program counts backward from each terminal phase. A binary
decision diagram represents all starts that reach that phase within a given
number of sweeps. The program checks containment and disjointness as the
sets grow, compares all seven rows to manuscript.typ and also computes
the 24- and 27-site cases. It reconstructs the coefficients and potential
in equation (3) from the cycles of the graph of overlapping four-bit words.

To rebuild the PDF using Typst 0.15.1 (bundled in typst-py 0.15.2), run

  typst compile manuscript.typ manuscript.pdf

The manuscript uses Libertinus Serif and DejaVu Sans Mono. No template,
network service or project-specific package is required to compile it.
