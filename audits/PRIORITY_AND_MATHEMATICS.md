# Q3190 independent private referee report

**Proof verdict. Pass, high confidence.** The packet proves Conjecture 5.5 of Klausen's arXiv v3 for every positive coupling \(G\) on \(HS(\ell^2(\mathbb Z))\), with \(H=-\widetilde\Delta\), range \(l=1\), and phase \(\delta=0\). **Prior resolution. None found in the primary sources searched, moderate confidence.** The original paper establishes the free quadrilateral, the lower inclusion and the scalar rank-one test. The packet closes the conjecture by solving that test on the exterior resolvent branch.

ZIP SHA-256 dce7291ec7f268ce2c88fc392a3aee3606f28d962cdd6f77dc8c20613306ac33. The independently recomputed member digests agree with all three entries in SHA256SUMS.

## Checked diagram

    Im z                    +4i
                              ●
                           /     \
                          /       \
               -8G  ●-----------------●  0    Re z
                          \       /
                           \     /
                              ●
                             -4i

The diamond is filled and contains its four vertices. Any admissible root \(X=-1\) gives a value on the internal real diagonal.

## Source and operator space

Section 1.1, equation (1), fixes the Hilbert–Schmidt space and \(G>0\). Equation (22) gives \(H=-(S+S^*)\). Equation (30), at \(l=1,\delta=0\), gives \(L_k=|\delta_k+\delta_{k+1}\rangle\langle\delta_k-\delta_{k+1}|\). Corollaries 3.3–3.4 already identify the free-spectrum inclusion and characterize the extra spectrum by a determinant equation. Proposition 5.4 gives the free quadrilateral. Conjecture 5.5 on printed p. 11 asserts equality for this full generator. The corresponding conjecture is 5.6 in the 2022 v1 by Klausen and Werner and 5.5 in Klausen's 2023 dissertation. V3 is attributed to Klausen alone. [v3, p. 2](https://arxiv.org/pdf/2206.09879v3#page=2), [v3, p. 6](https://arxiv.org/pdf/2206.09879v3#page=6), [v3, p. 8](https://arxiv.org/pdf/2206.09879v3#page=8), [Proposition 5.4](https://arxiv.org/pdf/2206.09879v3#page=10), [Conjecture 5.5](https://arxiv.org/pdf/2206.09879v3#page=11), [v1](https://arxiv.org/pdf/2206.09879v1#page=27), [dissertation](https://noter.math.ku.dk/phd23frk.pdf).

## Independent algebra and boundary checks

1. Each \(L_k^*L_k=2|\delta_k-\delta_{k+1}\rangle\langle\delta_k-\delta_{k+1}|\). The sum is \(4I-2(S+S^*)\), and the commutator is \(i[S+S^*,\rho]\). Fourier transform in the center coordinate \(y+r/2\), \(r=x-y\), is unitary by ordinary Fourier on each fixed \(r\) followed by a phase multiplier. The \(r-1\) coefficient is \(a=2(Gc+s)\), and the \(r+1\) coefficient is \(b=2(Gc-s)\), with \(c=\cos(q/2)\), \(s=\sin(q/2)\). The jump's transformed scalar has coefficients \(u=(-1,2c,-1)\) and its output \(v=(1,2c,1)\), in the order \((-1,0,1)\).
2. The free symbol is \(-4G+4Gc\cos\theta+4is\sin\theta\). In the two coordinates \(u_\pm=\cos(q/2\pm\theta)\) this is \(-4G+2G(u_++u_-)+2i(u_--u_+)\). The angle sum can be set in \([-\pi,\pi]\) by modifying one angle by a multiple of \(2\pi\), so the pair fills the closed square. Long normalized waves supported at \(r\ge2\) annihilate the jump term and have \(O(n^{-1/2})\) residual at a free symbol value. Localizing in a positive-measure \(q\)-neighborhood using norm continuity proves membership in the full spectrum. One-sided neighborhoods cover the endpoints and in particular the four vertices.
3. For \(z\) outside the diamond set \(\lambda=z+4G\). On \(|\xi|=M=\max(|a|,|b|)\), the map \(\xi+ab/\xi\) traces the free curve. The connected complement of the translated diamond supplies a path to large \(\lambda\) along which no root of \(\xi^2-\lambda\xi+ab=0\) can cross this circle. Consequently exactly one root satisfies \(|\xi|>M\). When \(ab=0\) this root is simply \(\lambda\). The assumptions \(G>0\), \(c^2+s^2=1\) exclude \(M=0\).
4. The rank-one scalar is the average of \((4c^2-2-e^{2i\theta}-e^{-2i\theta})/(\lambda-ae^{i\theta}-be^{-i\theta})\). Factor its denominator using the strict-branch root \(\xi\) and take the constant coefficient of the absolutely convergent geometric series. The scalar is \([4c^2-2-(a^2+b^2)/\xi^2]/[\xi-ab/\xi]\). For \(X=\xi/(2G)\), \(t=s/G\), the condition that \(G\) times this scalar equal 1 gives \((X+1)(X^2-2c^2X+c^2+t^2)=0\). Both quadratic roots have modulus \(\sqrt{c^2+t^2}\), including the repeated case. Neither satisfies \(|X|>|c|+|t|\). The root \(X=-1\) is admissible only if \(|c|+|t|<1\), and then \(z=-6G-2Gc^2+2Gt^2\) lies in \((-8G,-4G)\), inside the diamond. The packet's weaker range \([-8G,0]\) is valid.
5. The full fibers are norm-continuous on the compact closed interval. For each exterior \(z\), continuity of inversion gives the uniform inverse bound needed for a nonnormal direct integral. The center gauge endpoint representatives are related by multiplication by \((-1)^r\) and need only be continuous on the chosen interval. Degenerate free curves at \(q=0,\pm\pi\) are segments. One-sided shifts satisfy the same geometric expansion with one factor equal to 1. The source assumes \(G>0\). If \(G=0\) is included in a broader statement, the free symbol alone immediately gives the degenerate segment \([-4i,4i]\).

## Earlier work and novelty

- V1, the dissertation and v3 all frame the same target as conjectural. V3 expressly reports numerical evidence after developing the scalar relation. The existing work supplies the method and the lower inclusion. The proof packet's factorization and strict-branch exclusion settle the question. The v3 record dated 29 September 2025 lists no journal reference. [v1](https://arxiv.org/pdf/2206.09879v1#page=27), [dissertation](https://noter.math.ku.dk/phd23frk.pdf), [v3 conjecture and scalar relation](https://arxiv.org/pdf/2206.09879v3#page=11), [revision record](https://arxiv.org/abs/2206.09879).
- Klausen–Warzel Example 2.4 uses the same coherence-creation jump on edges of a graph. Its estimates concern the effective non-Hermitian Hamiltonian and decay of matrix elements, including a diffusive closing scale in finite volumes. The paper points back to the Klausen preprint for the one-dimensional spectral analysis. [Klausen–Warzel, Example 2.4 and §§3.2–3.3](https://link.springer.com/article/10.1007/s00023-024-01528-w).
- The constructive zero-membership theorem handles a broader class, while membership of zero for the exact model already follows from Proposition 5.4 and the lower inclusion. This nearby result supplies no exclusion of exterior points. [Zero-membership proof dossier](https://www.trureturing.org/research/klausen-2025-lattice-lindbladian-zero-spectrum/).
- Searches using the arXiv identifier, conjecture number, geometry, author and dissipator type gave no earlier solution in the searched sources. The physically related wire work and general spectral estimates have different conclusions. Zhang–Barthel bounds gaps and establishes nonpositivity of the real part, and the spectral-disk paper treats purely dissipative generators. [Diehl et al.](https://arxiv.org/abs/1105.5947), [Zhang–Barthel](https://arxiv.org/abs/2504.02256), [Spectral Disks for Quantum Markov Generators](https://arxiv.org/abs/2611.23556).

No mathematical repair identified. The priority finding is limited to the sources searched.
