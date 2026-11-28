# The quadrilateral spectrum of a non-normal lattice Lindbladian

[![Repository verification](https://github.com/DannyExperiments/quadrilateral-lindblad-spectrum/actions/workflows/verify.yml/badge.svg)](https://github.com/DannyExperiments/quadrilateral-lindblad-spectrum/actions/workflows/verify.yml)
[![Exterior branch diagnostic](https://github.com/DannyExperiments/quadrilateral-lindblad-spectrum/actions/workflows/diagnostics.yml/badge.svg)](https://github.com/DannyExperiments/quadrilateral-lindblad-spectrum/actions/workflows/diagnostics.yml)
[![Partial Lean check · exterior branch algebra](https://github.com/DannyExperiments/quadrilateral-lindblad-spectrum/actions/workflows/lean.yml/badge.svg)](https://github.com/DannyExperiments/quadrilateral-lindblad-spectrum/actions/workflows/lean.yml)
[![PDF build](https://github.com/DannyExperiments/quadrilateral-lindblad-spectrum/actions/workflows/pdf.yml/badge.svg)](https://github.com/DannyExperiments/quadrilateral-lindblad-spectrum/actions/workflows/pdf.yml)
[![DOI](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.24638409-blue)](https://doi.org/10.5281/zenodo.24638409)

For each \(G>0\), the nearest-neighbor, zero-phase lattice Lindbladian has Hilbert–Schmidt spectrum equal to the filled quadrilateral with vertices \(-8G,-4i,0,4i\). This proves Conjecture 5.5 in Frederik Ravn Klausen's arXiv v3. [Original question, printed p. 11](https://arxiv.org/pdf/2206.09879v3#page=11).

[Manuscript](paper/main.pdf) · [Full proof](proof/PROOF.md) · [Mathematics and priority audit](audits/PRIORITY_AND_MATHEMATICS.md) · [Reproducibility](REPRODUCIBILITY.md)

![Three-dimensional guide to momentum slices of the spectral quadrilateral](figures/guide.gif)

Each blue curve is the Laurent symbol at one momentum \(q\), drawn at a height proportional to \(q\). Projecting all such curves to the complex plane fills the teal diamond. The rank-one determinant adds no exterior point because its quadratic roots violate the resolvent branch condition and its remaining admissible root lies on the real diagonal.

The [Lean companion](formalization/README.md) checks supporting algebra. The manuscript supplies the Fourier, resolvent and direct-integral steps. The repository links and version DOI have been prepared for the release candidate.
