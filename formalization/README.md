# Partial Lean check

Lean 4.30.0 verifies the cubic factorization, discriminant identity, squared modulus identity for the conjugate quadratic roots under the corresponding real-part condition, and two normalized rational bounds for the real-axis candidate. The manuscript proves the spectral theorem using those algebraic steps over the real and complex numbers along with operator arguments. From this directory run

    lean -DwarningAsError=true ExteriorBranch.lean

The kernel axiom inventory is recorded in [the receipt](../receipts/lean-axioms.txt). The Lake package has no external dependencies.
