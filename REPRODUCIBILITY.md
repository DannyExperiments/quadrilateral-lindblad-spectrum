# Reproducibility

From the repository root, run

    python3 -IB verification/branch_diagnostic.py > /tmp/q3190-output.txt
    diff -u verification/EXPECTED.txt /tmp/q3190-output.txt
    shasum -a 256 -c SHA256SUMS.txt

The rational diagnostic evaluates the factorization and branch comparisons on sampled points. The theorem follows from the analytic proof. For the distinct manuscript, visual and Lean checks see [PDF build](paper/BUILD.md), [graphic rebuild](figures/README.md) and [Lean check](formalization/README.md).
