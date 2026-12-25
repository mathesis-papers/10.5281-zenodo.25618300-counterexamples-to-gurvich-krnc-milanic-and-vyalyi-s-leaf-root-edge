Counterexamples to the leaf-root edge-deletion conjecture
Haobo Ma and Wenlin Zhang, 2026. CC BY 4.0.

From this directory run tectonic note.tex with Tectonic 0.17.0.
The bibliography is part of note.tex.
Run python3 verify.py > finite-checks.json with Python 3.10 or later.
Expected SHA-256 of the UTF-8 output with LF endings:
0b3f9cb73c534f72ad5999a454680f3d8c9c4372d6aa3204d2b35684b1d8f608

The program tests every oriented path, isolated root and extension in
equal-arm stars of lengths 1 through 6 with 3 through 6 arms. It independently
enumerates the six-vertex injections in the nine-vertex tree. It tests all
minimum tree examples for 4 <= L <= 12 and 2 <= i <= L-2 by looking for a
nonclosable extension at each copy. Controls remove one branch or move the
second root to within one edge of an end. The general proof is in Theorem 1.
