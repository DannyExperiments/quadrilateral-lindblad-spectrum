# Q3190: Exact quadrilateral spectrum of the non-normal dissipator

## Exact claim and source

Frederik Ravn Klausen, [*Spectra of generators of Markovian evolution in the thermodynamic limit*, arXiv:2206.09879v3](https://arxiv.org/pdf/2206.09879v3#page=11), printed p. 11, Conjecture 5.5: “\(\sigma(L)=\sigma(T)=\operatorname{conv}(-8G,-4i,0,4i)\).” This is the nearest-neighbor, zero-phase case of (30), acting on Hilbert–Schmidt operators. The [2023 dissertation](https://www.math.ku.dk/bibliotek/arkivet/phd-theses/phd23frk.pdf) contains the earlier version, also labeled Conjecture 5.5; the [paper revision record](https://arxiv.org/abs/2206.09879) lists v3 (September 2025), without a journal reference. We prove the equality for every \(G>0\).

## Derive the fibers from the original operators

Let \(S\delta_x=\delta_{x+1}\), \(A=S+S^*\), and use Hamiltonian \(H=-A\) (adding a scalar to it would not affect the commutator). The jumps from (30) are \(L_k=|\delta_k+\delta_{k+1}\rangle\langle\delta_k-\delta_{k+1}|\). Then \(\sum_k L_k^*L_k=4I-2A\); the generator is
\[
L\rho=i[A,\rho]+G(A\rho+\rho A-4\rho)+G\sum_k L_k\rho L_k^* .
\]
The sums follow by their matrix entries on finite kernels, and the fiber formulas below establish the bounded extensions on the Hilbert–Schmidt space.

Identify the space with square-summable kernels and set
\[
f_r(q)=\sum_{j\in\mathbb Z}e^{-iq(j+r/2)}\rho_{j+r,j},\qquad -\pi\le q\le \pi .
\]
With normalized measure \(dq/(2\pi)\) this is unitary by the discrete Fourier isometry for each \(r\). Write \(c=\cos(q/2),\, s=\sin(q/2)\). The non-jump part is a Laurent operator
\[
(T(q)f)_r=-4G f_r+a f_{r-1}+b f_{r+1},\quad
a=2(Gc+s),\quad b=2(Gc-s).
\]
Indeed the left and right shifts contributing to \(f_{r-1}\) have coefficients \((G+i)e^{-iq/2}\) and \((G-i)e^{iq/2}\), and the phases reverse for \(f_{r+1}\).

For a single jump, the output is the outer product of \(\delta_k+\delta_{k+1}\) with itself times \(\rho_{k,k}+\rho_{k+1,k+1}-\rho_{k,k+1}-\rho_{k+1,k}\). Fourier summation at \(k+1/2\) gives this scalar the transform \(2cf_0-f_1-f_{-1}\). Both off-diagonal outputs are at that center, while the diagonal outputs' relative phases are \(e^{\pm iq/2}\). Thus the full fiber is \(T(q)+Gvu^\top\), with vectors \(v=(1,2c,1)^\top\), \(u=(-1,2c,-1)^\top\) on coordinates \((-1,0,1)\), zero elsewhere. All fibers are norm-continuous on the closed interval (the endpoints need not be identified in the chosen gauge).

Fourier transforming \(r\) with convention \(f\mapsto\sum_r f_r e^{ir\theta}\) gives free symbol \(-4G+ae^{i\theta}+be^{-i\theta}\). Its union over \(q\) and \(\theta\) is the quadrilateral \(D=\operatorname{conv}(-8G,-4i,0,4i)\), as in [Proposition 5.4, p. 10](https://arxiv.org/pdf/2206.09879v3#page=10). Directly, up to a sign in the imaginary coordinate this symbol is the affine image of \((\cos(q/2+\theta),\cos(q/2-\theta))\); the pair ranges over \([-1,1]^2\) since one may change either angle by \(2\pi\) to place their sum in \([-\pi,\pi]\). Every free symbol value is also in the full spectrum: at any fixed parameter, normalized long truncated plane waves supported in \(r\ge2\) avoid the rank-one term and have residual of size \(O(n^{-1/2})\) at that value as their length \(n\) tends to infinity. Localizing each truncated wave to a sufficiently short positive-measure \(q\)-interval about the parameter, normalizing and using norm continuity gives approximate eigenvectors of the full operator. This works with one-sided intervals at the endpoints.

## Resolvent and branch exclusion

Fix \(z\notin D\), set \(\lambda=z+4G\), and consider any \(q\). The point \(\lambda\) is in the unbounded exterior of the centered free ellipse \(ae^{i\theta}+be^{-i\theta}\) (possibly a segment). Indeed the free ellipse and its filled interior are in the convex translate \(D+4G\). The equation
\[
\xi^2-\lambda \xi+ab=0
\]
has exactly one root with \(|\xi|>\max(|a|,|b|)\). For large \(|\lambda|\) it has one large and one small root. A root on the bounding circle would put \(\lambda=\xi+ab/\xi\) on the free symbol curve: parametrize \(\xi=ae^{i\theta}\) or \(\xi=be^{-i\theta}\) according to which coefficient has larger modulus. Thus the root count is constant on the connected exterior. The same argument covers one vanishing coefficient; if both vanish take \(\xi=\lambda\). In particular \(w=\xi-ab/\xi\ne0\).

The rank-one inverse criterion says that \(z\) would fail to be invertible in the full fiber exactly when \(1=G u^\top(z-T(q))^{-1}v\). In the Fourier representation the numerator in this scalar integral is \(4(c^2-\cos^2\theta)=4c^2-2-e^{2i\theta}-e^{-2i\theta}\), because the transforms of \(u,v\) have opposite signs on the cosines. Factor the denominator by
\[
\lambda-ae^{i\theta}-be^{-i\theta}=
\xi(1-(a/\xi)e^{i\theta})(1-(b/\xi)e^{-i\theta}).
\]
Both inverse factors have absolutely convergent geometric expansions by the strict branch inequality. Averaging their product divided by \(\xi\) gives \(1/w\); averaging after multiplication by \(e^{2i\theta}\) or \(e^{-2i\theta}\) gives \((b/\xi)^2/w\) or \((a/\xi)^2/w\), respectively. The singularity condition is therefore
\[
1=\frac{G}{w}(4c^2-2-(a^2+b^2)/\xi^2).
\]
Put \(X=\xi/(2G)\) and \(t=s/G\). Use \(ab=4G^2(c^2-t^2)\) and \(a^2+b^2=8G^2(c^2+t^2)\), multiply the equation by \(wX^2/(2G)\), and rearrange to obtain
\[
0=X^3-(2c^2-1)X^2-(c^2-t^2)X+(c^2+t^2)
  =(X+1)(X^2-2c^2X+c^2+t^2).
\]
The quadratic discriminant is \(-4[c^2(1-c^2)+t^2]\), so both roots (including the repeated real case) have modulus \(\sqrt{c^2+t^2}\). This is at most \(|c|+|t|\), whereas the exterior root must have \(|X|>|c|+|t|\). The remaining possibility \(X=-1\) requires \(|c|+|t|<1\), and it gives the real value
\[
z=\xi+ab/\xi-4G=-(6+2c^2)G+2Gt^2\in[-8G,0].
\]
This contradicts \(z\notin D\). Consequently all the fibers are invertible there. Norm continuity of the fibers and of inversion on the compact parameter interval gives a uniform inverse bound; the pointwise inverses are consequently an inverse of the direct integral. This proves the reverse spectrum inclusion and hence equality.

## Literature check (2026-11-28)

The author already proved the free spectral union (Proposition 5.4) and reduced the extra eigenvalues to a scalar determinant in Section 5.2. The conjecture explicitly records numerical evidence only for the absence of extra spectrum. The contribution here is the factored determinant in the exterior branch and its exact exclusion, rather than that general reduction. [The later constructive zero-spectrum result](https://www.trureturing.org/research/klausen-2025-lattice-lindbladian-zero-spectrum/) handles finite-range translation-invariant jumps in greater generality, but gives only membership of zero, not the nonspectral region. Searches by author, conjecture, section, operator and quadrilateral found no exact earlier settlement. No priority certification, finite-volume or non-Hilbert–Schmidt claims are made.
