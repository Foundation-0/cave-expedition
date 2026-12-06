# Referee digest: research agent "bio-geometry" (memory checkpoints 1-31)

## Agent summary
- Role: a long-running "specialist discovery and verification" agent. It started out turning biological structures into exact rational (Z/Q) operators. It then drifted into four other kinds of work: (a) exact algebra and interval certification for the three-point-charge Maxwell problem, (b) "art lineage" exact-geometry pillars, (c) small Lean 4 kernel certificates (Init only, no Mathlib) for numbers produced by other tracks, and (d) ML/GPU studies (HoloSphere transformer ablations, steering, quantization audits). Much of its effort went into mutation-testing and hygiene work, which is skipped here.
- Date range: 2026-11-22T19:12Z to 2026-11-26T19:14Z. There are 31 checkpoints.
- Research threads:
  1. Track S18: biomimetic structural operators (orb web, beaver-dam cascade, burrow cycles, stitch shear-lag, Euplectella bracing, Maraldi cell base). Only the Maraldi and floor-bracing parts reached a stated result.
  2. Track S20a: independent certification of 11 equilibria for 4 point charges (beating Maxwell's 9), plus a fold wall.
  3. Track S21g: three positive charges. Barycentric Hessian identities, the degree-6 polynomial P_min, the log-charge Jacobian, the incentre theorem, the isosceles fold/pitchfork, and interval univalence boxes. **This is the scientifically weightiest thread.**
  4. Track S35: geometric-algorithmic "art lineage" (Uccello, Piero, Dürer, Mondrian, Riley, LeWitt). Exact combinatorics and algebra.
  5. Lean 4 kernel certificate bundles (S48, S57, CEER, S77/S79, S87, S96, S101): many small arithmetic and inequality theorems.
  6. Portals 1 and 4 "natural systems": homeostatic scaling obstructions, Murray's law, Physarum γ=1 vs γ=2, Thomson/Schur, Braess.
  7. ML/GPU: Mellin-GLU "CPU inside an LLM" audit (S77), beyond-LoRA adapters (S96), HoloSphere-V3 T=8192 ablation, Plato's-Key transfer (Probe B), rational Cayley steering (S131).
  8. Misc: S38 (Mars terraforming energy, Leontief), Ramanujan/perfect-number catch (S40), Al-Jazarī/Dougong hysteresis thermal governor, energy-claim regex guard.

## Results ledger

### R01  Three-charge equilibrium: Lami map, stiffnesses equal barycentric coordinates, trace = 1   (tier A)
- first/last checkpoint: 5 / 7
- verbatim: "$$q_k = \kappa \, \lambda_k r_k^3 \quad (k = 1, 2, 3), \qquad \kappa > 0.$$" ; "Setting $\kappa = 1$ gives $c_k = q_k / r_k^3 = \lambda_k$, hence $\operatorname{tr} H(x) = \lambda_1 + \lambda_2 + \lambda_3 = 1 > 0$ IDENTICALLY" ; CP7: "normalized stiffnesses equal barycentric coordinates identically: $\lambda_k \equiv \mu_k$, and exact Lami charge map is $q_k(\mu) = \mu_k r_k(\mu)^3$."
- gloss: Three positive charges q_k sit at the vertices A_k of a triangle. The potential is V = Σ q_k/r_k, where r_k = |x−A_k|. A point x inside the triangle has barycentric coordinates μ_k (or λ_k), with μ_k > 0 and Σμ_k = 1. x is an equilibrium (∇V = 0) exactly when the charges are proportional to μ_k r_k³. So every interior point is an equilibrium for a one-parameter family of charge vectors (the "Lami inverse map"). After normalising by S = Σ q_k/r_k³, the in-plane Hessian has trace exactly 1.
- evidence stated: derived on paper; later implemented in an oracle ("COMPLETE, not yet executed", CP7).
- assessment: routine. The proof uses the 1-D kernel of affine dependence and the fact that the in-plane trace of the Hessian of 1/r is 1/r³. It underpins everything else in S21g, and the source cites the point-charges repo's NOTE.md §3 for the inverse-map reformulation.
- check: numeric check on 2000 random triangles and points: |∇V| < 1e-15 and |tr H̃ − 1| < 1e-15. **Confirmed.**
- where written: `studies/audit-s21g-n3-maxwell-exact-bound/point_charges_n3_oracle.py` (local branch, not pushed).
- understood: yes

### R02  Closed forms for det of the normalised Hessian, and the degree-6 polynomial P_min   (tier A)
- first/last: 5 / 7
- verbatim (CP7): "$$\det \tilde{H}(x) = \frac{1}{4} - \frac{9}{4}\left|\sum_{k=1}^{3} \lambda_k e^{2i\theta_k}\right|^2 = 9\left(\mu_1\mu_2\sin^2\alpha_3 + \mu_2\mu_3\sin^2\alpha_1 + \mu_3\mu_1\sin^2\alpha_2\right) - 2 = \frac{2\,P_{\min}(\mu)}{r_1^2(\mu)\,r_2^2(\mu)\,r_3^2(\mu)},$$" with "$P_{\min}(\mu) = 18\Delta^2 \mu_1\mu_2\mu_3(\mu_2\mu_3 a^2 + \mu_3\mu_1 b^2 + \mu_1\mu_2 c^2) - r_1^2(\mu) r_2^2(\mu) r_3^2(\mu)$" and "$r_1^2(\mu) = \mu_2^2 c^2 + \mu_3^2 b^2 + \mu_2\mu_3(b^2+c^2-a^2)$ (cyclically)". CP5 has the same result written as "$$\det H(x) = \frac{36 \Delta^2 \, \lambda_1 \lambda_2 \lambda_3 \, (\lambda_1\lambda_2 a_3^2 + \lambda_2\lambda_3 a_1^2 + \lambda_3\lambda_1 a_2^2)}{r_1^2(\lambda) r_2^2(\lambda) r_3^2(\lambda)} - 2.$$" plus the alternative "$r_1^2(\lambda) = \lambda_2 a_3^2 + \lambda_3 a_2^2 - (\lambda_1\lambda_2 a_3^2 + \lambda_2\lambda_3 a_1^2 + \lambda_3\lambda_1 a_2^2)$".
- gloss: Symbols: θ_k is the direction angle of x−A_k; α_k is the angle at x subtended by the side opposite A_k; Δ is the triangle area; a, b, c (also written a_1, a_2, a_3) are the side lengths. With these, the normalised Hessian is H̃ = ½I + (3/2)Σμ_k R(2θ_k). So det H̃ = 1/4 − (9/4)|z|², where z = Σμ_k e^{2iθ_k}. Rewriting |z|² with sin² of the subtended angles, then using sin²α_k = 4Δ²μ_k²/(r_i²r_j²) and Leibniz's identity Σμ_k r_k² = Σμ_iμ_j a_k², gives a ratio of polynomials. So "x is an in-plane local minimum" (det H̃ > 0, the set R_min) is equivalent to P_min(μ) > 0, which needs no square roots.
- evidence stated: derived by hand; planned "machine precision" check (CP5 step a).
- assessment: new computation. Each step is elementary, but the explicit square-root-free polynomial criterion for R_min is a useful, citable reformulation. Three small blemishes:
  - CP5's middle expression reads "−2(Σλ_k²)" on one side and "−2(Σλ_k)²" on the other. Only the second is right; the first is a typo.
  - CP7 calls P_min "homogeneous degree 6", but its first term has degree 5 in μ. It becomes homogeneous only after multiplying by Σμ_k = 1.
  - Δ² is not integer-coefficient in (a²,b²,c²); 16Δ² is.
- check: 2000 random triangles and interior points. All three equalities, and both r_1² formulas, hold to 1e-14. **Confirmed.**
- where written: S21g oracle (local).
- understood: yes

### R03  Log-charge Jacobian identity   (tier A)
- first/last: 7 / 7
- verbatim: "For $L(\mu) = (\ln(q_1/q_3), \ln(q_2/q_3))$, the Jacobian $DL(\mu) \in \mathbb{Q}^{2 \times 2}$ has ZERO square roots and ZERO logs, and satisfies the exact algebraic identity: $$\det DL(\mu) \equiv \frac{\det \tilde{H}(\mu)}{\mu_1 \mu_2 \mu_3} \equiv \frac{2\,P_{\min}(\mu)}{\mu_1 \mu_2 \mu_3\, r_1^2(\mu)\, r_2^2(\mu)\, r_3^2(\mu)}$$"
- gloss: Consider the inverse map from a point (μ_1, μ_2) to the projective charge ratio, written in log coordinates. Its Jacobian determinant equals det H̃ divided by μ_1μ_2μ_3. So the inverse map is a local diffeomorphism exactly where det H̃ ≠ 0, and it preserves orientation on R_min. This is the link CP5 announced ("Differentiating ∇V(x;q(x))=0 … links det(DZ) directly to det H"). It makes Maxwell's bound for n=3 equivalent to "L is injective on R_min".
- evidence stated: "pre-verified", derivation not shown.
- assessment: plausible new claim, now numerically confirmed with no missing constant factor. It is the key ingredient for the Gale–Nikaido univalence approach (R06).
- check: central finite differences at 6 random triangles and points. The ratio det DL / (det H̃/μ_1μ_2μ_3) = 1.000000 every time (values ranged from −930 to +5.26). **Confirmed exactly.**
- where written: S21g oracle (local).
- understood: yes

### R04  Incentre theorem: H̃ is isotropic at the incentre of every triangle, so R_min is never empty   (tier A)
- first/last: 7 / 7
- verbatim: "At the incenter $I$ ($\mu_I = (a, b, c)/(a+b+c)$) of EVERY non-degenerate triangle, $r_k \cos\alpha_k = -\rho$ (inradius) identically for $k=1,2,3$, forcing $\sum_{k=1}^3 \lambda_k(I) e^{2i\theta_k(I)} \equiv 0$, $\tilde{H}(I) \equiv \frac{1}{2} I_2$, $\det \tilde{H}(I) \equiv +\frac{1}{4}$, and $8 P_{\min}(\mu_I) \equiv r_1^2 r_2^2 r_3^2 > 0$." ; "Hence $R_{\min}(\triangle) \ne \emptyset$ for EVERY non-degenerate triangle (even arbitrarily flat triangles $h/c \to 0$ where Cartesian rasters miss $R_{\min}$ because its size scales with $\rho$)."
- gloss: At the incentre, the weighted sum of the doubled direction phases vanishes. So H̃ = ½I, and the incentre is always a strict in-plane minimum, for the charges q_k = μ_k r_k³ that make it an equilibrium. Hence every triangle has m_1 ≥ 1 for some charge vector. The source attributes the vanishing to "r_k cos α_k = −ρ", where ρ is the inradius. I could not reconstruct which angle α_k means there, so I flag that one sentence.
- evidence stated: proof sketch; Weierstrass quarter-angle rational triangles "certified down to v1=v2=1/100000".
- assessment: plausible new claim (verified). It **refutes the agent's own CP5 conjecture** that flat or obtuse triangles have R_min = ∅ (see Negative results). It also explains the "487 flat triangles" in the repo's NOTE.md as raster resolution failures.
- check: |Σμ_k e^{2iθ_k}| at the incentre over 2000 random triangles: max 7.7e-14. For a needle triangle with height 1e-4: 1.3e-12. **Confirmed.**
- where written: S21g oracle (local).
- understood: partly (the result is confirmed; the "r_k cos α_k = −ρ" justification is not understood)

### R05  Isosceles symmetry axis: exact fold and pitchfork, y_pitch = 2 y_*   (tier A)
- first/last: 7 / 7
- verbatim: "Along the altitude $x = (0, y)$ of ANY isosceles triangle $A_1=(-1,0), A_2=(1,0), A_3=(0,h)$ ($h > 0$) with symmetric charges $(1,1,q)$: cubic terms cancel identically, giving saddle-node fold $2h y^2 + 3y - h = 0 \implies y_* = \frac{-3+\sqrt{9+8h^2}}{4h}$ ($V_{yy}=0$) and pitchfork $h y^2 + 3y - 2h = 0 \implies y_{\mathrm{pitch}} = 2 y_*$ ($V_{xx}=0$), with $0 < y_* < y_I < 2 y_* < h$" ; "Exact rational Pythagorean heights $h = \frac{3k}{k^2 - 2}$ (`k = 2, 3, 10, 100`) yield exact rational $y_* = 1/k$, $y_{\mathrm{pitch}} = 2/k$".
- gloss: On the symmetry axis, let q(y) be the apex charge that makes (0,y) an equilibrium. The vertical curvature vanishes at y_* and the horizontal curvature at exactly 2y_*. The incentre height y_I lies strictly between them. Substituting y = 2Y into the second quadratic gives twice the first, which is why y_pitch = 2y_*.
- evidence stated: derived; Krawczyk boxes on "weierstrass_flat_iso".
- assessment: new computation. It is elementary but clean, and it matches the classical "equal charges" picture.
- check: numeric Hessian along the axis for h ∈ {0.3, 1, √3, 3}. The zeros of V_yy and V_xx coincide with y_* and 2y_* to 6 digits, and y_* < y_I < 2y_* holds. For k=2 (h=3): y_* = 1/2, y_pitch = 1. **Confirmed.**
- where written: S21g oracle (local).
- understood: yes

### R06  4D interval Gale–Nikaido univalence boxes; Krawczyk certification of 14 equilibria   (tier B)
- first/last: 7 / 7
- verbatim: "Equilateral 4D box (`64` sub-boxes): $a^2, b^2 \in [255/256, 257/256], c^2 = 1$, $K_{\mathrm{eq}} = [1/3 \pm 1/128]^2$, preconditioner $A_{\mathrm{eq}} = \begin{pmatrix} 4/9 & -2/9 \\ -2/9 & 4/9 \end{pmatrix}$ -> `min_pmin > +0.000576`, `min_det_sym > +0.594345`." ; right (3,4,5) box "`min_pmin > +2.782278`, `min_det_sym > +0.670078`" ; "`n3_weierstrass_iso_acute` (`4` eqs: `m1=1, m2=3`) … `n3_weierstrass_skew_2eq` (`2` eqs: `m1=0, m2=2`), all satisfying $m_2 - m_1 = 2 = n - 1$."
- gloss: The boxes are small 4-parameter regions (two squared side lengths and the point's coordinates) near the equilateral and 3-4-5 shapes. On them, P_min > 0 and the preconditioned symmetric part of DL is positive definite. By the Gale–Nikaido theorem this makes L injective on those patches, which is local evidence for Maxwell's bound of 4. Separately, interval-Newton (Krawczyk) boxes certify 4+4+4+2 equilibria in four rational configurations.
- evidence stated: script (oracle, at first written but untested); later an amended signed commit with 5 files (CP8).
- assessment: concrete new computation of local scope only. The source itself states it does "NOT claim global proof of N_eq ≤ 4".
- check: not checked
- where written: S21g branch `feat/n3-maxwell-bound-exact-proof`, 5 files, not pushed (CP8).
- understood: yes

### R07  Background facts for n=3 (Morse count, bounds)   (tier C)
- first/last: 5 / 5
- verbatim: "$m_2 - m_1 = n - 1 = 2 \implies \#\text{equilibria} = 2 m_1 + 2$" ; "Best known upper bound: $6$ ($m_1 \le 2$) by Gabrielov–Novikov–Novikov–Shapiro (arXiv:2607.28785, July 2026); $4$ ($m_1 \le 1$) for equal charges (Tsai 2015)".
- gloss: Here m_1 is the number of index-1 critical points (in-plane minima) and m_2 the number of index-2 critical points. Morse theory then reduces Maxwell's bound for three charges to m_1 ≤ 1.
- assessment: known (as cited; the 2026 citations were not checked).
- check: not checked
- understood: yes

### R08  Four charges: 11 equilibria certified independently, plus the 11→9 fold wall   (tier B)
- first/last: 3 / 3
- verbatim: "Independently certified ALL `3/3` four-charge configurations … `33/33` pairwise-disjoint non-degenerate equilibria, `11 > Maxwell's bound 9` each, `(m1=4, m2=7, m2-m1=3)`" ; "`q2(tau) = 1 + tau`, `tau_lo = 4239/125000000` -> `11` eq, `tau_hi = 33913/1000000000` -> `9` eq" ; "MVT centered form projected along the fold null vector $v^\top \nabla V(m) + (v^\top H(B))(B - m)$ kills linear dependency overestimation and certifies $0 \notin \nabla V_{\tau_{\mathrm{hi}}}(B_{\mathrm{annih}})$ in `48` leaves (`0.18s`)".
- gloss: This is an independent pure-rational re-certification of an external counterexample to Maxwell's conjectured (n−1)² = 9 bound for n=4. It adds an exclusion proof that two equilibria have annihilated after a 1e-9-scale perturbation of one charge. The method note is real: centring the mean-value form along the fold's null direction defeats interval dependency blow-up (4000 leaves down to 48).
- evidence stated: script plus mutation counts (stated).
- assessment: N1-level re-certification of an external result, with a useful numerical-method remark. Arithmetic: tau_lo = 4239/125000000 = 3.3912e-5 and tau_hi = 33913/1e9 = 3.3913e-5. They differ by 1e-9, as claimed.
- check: not checked (the interval certificates are not reproducible here)
- where written: Track S20a directory (stated).
- understood: yes

### R09  Biomimetic operator programme (Track S18) as specified   (tier B, mostly a plan)
- first/last: 1 / 1
- verbatim: "$\Delta f_{e'} / f_e = \frac{k_{e'} b_{e'}^\top L_K^+ b_e}{1 - k_e b_e^\top L_K^+ b_e} \in \mathbb{Q}$" ; "reduces per-structure overturning moment by exact integer factor **$K^3$** ($M_{\mathrm{mono}} / M_{\mathrm{stage}} = K^3$) and total horizontal foundation shear by exact factor **$K$** ($\sum_{i=1}^K (H/K)^2 = H^2 / K$)" ; "$g_{t+1} = g_t / (1 + \alpha q_t^2)$ … vs … $g_{t+1} = g_t (1 + \beta q_t^2)$" ; "net zero-energy advective circulation is identically ZERO iff Betti number $\beta_1(G) = |E| - |V| + c = 0$" ; Volkersen "$T_{\mathrm{tear}}(m) \propto 1 - m d_h / L$", optimum "$1 < m^* < \lfloor L / d_h \rfloor$".
- gloss:
  - The first formula is the line-outage distribution factor from a Sherman–Morrison rank-1 update of the graph Laplacian: the share of the load on a deleted edge e that moves onto edge e'.
  - Hydrostatic thrust scales as h² and overturning moment as h³. Splitting a head H into K equal stages therefore divides the per-stage moment by K³ and the total shear by K.
  - The two conductance recursions model self-healing debris choke versus runaway piping.
  - Burrow ventilation driven by a gradient field is zero on a tree. Loop flow needs cycles (β_1 ≥ 1), which is the cycle-space/Kirchhoff fact.
  - Stitch count has an interior optimum between end-rivet overload and perforation tear.
- evidence stated: mission statement; no results reported later except the Maraldi and floor-bracing parts (R10, R11).
- assessment: all textbook (Sherman–Morrison/LODF; hydrostatics; Kirchhoff cycle space; Volkersen shear-lag). One caveat on the burrow claim: a steady potential-driven flow has zero circulation on any graph, cycles or not. Nonzero loop flow needs a non-conservative drive, here buoyancy differences around loops. "iff β_1 = 0" is therefore only true in that reading.
- check: K³ and K scalings checked mentally: per stage, M ∝ (H/K)³, so the ratio is K³; shear total K·(H/K)² = H²/K. Correct.
- where written: `EXP/track-s18-biomimetic-structural-operators/` (frozen per CP2; contents never itemised).
- understood: yes

### R10  Floor shell: asymmetric checkerboard load and anchor-pin Volkersen grading   (tier B)
- first/last: 1 / 3
- verbatim: "exact $M(L/4) = w_{\mathrm{asym}} L^2 / 64 = 3645/64\text{ kN}\cdot\text{m}$, thrust eccentricity `285/5552 m ≈ 51.33 mm` escaping un-ribbed `55 mm` shell vs staying inside `380 mm` ribbed cassette kern `63.33 mm`" ; "uniform `4`-pin Volkersen peaking `275 kN > 260 kN` FAIL vs graded `[1/6, 2/3, 1/6]` `245 kN <= 260 kN` PASS with zero extra holes, over-perforated `6`-pin rib tear `480 kN < 700 kN` FAIL".
- gloss: Two engineering checks on a ribbed floor repo:
  - Under a half-span load of 15/0 kPa, the thrust line moves about 51 mm off centre. That falls outside the kern (the "middle third", e/h ≤ 1/6) of a 55 mm unribbed shell but inside the kern of a 380 mm ribbed cassette (63.33 mm = 380/6).
  - A graded pin-stiffness distribution lowers the peak pin load below capacity without adding holes.
- evidence stated: script; "Dual-continent VERIFIED" (CP2). A verifier flagged a prose typo "38487/38 -> 84321/76".
- assessment: routine engineering computation. 285/5552 m = 51.33 mm is consistent, and 380/6 = 63.33 mm is the kern.
- check: arithmetic only: 285/5552 = 0.05133 m. Consistent.
- where written: floor-bracing interlock study directory (local).
- understood: partly (the load and geometry inputs are not shown)

### R11  Rhombic dodecahedron / Maraldi angle, insphere packing, tension-only web   (tier B)
- first/last: 1 / 2
- verbatim: "exact 14V/24E/12F RD geometry (edge$^2=3$, $\sqrt{2}:1$ diagonals, Maraldi $\cos\theta=-1/3$, dihedral $\cos\phi=1/2$ …) + exact primal-dual Farkas pyramid-insphere proof ($d_F = \frac{2}{3} n_F$, $r^2=2/9$, $D^2=8/9=4r^2$ …)" ; "$S_{\mathrm{maraldi}}^2/S_{\mathrm{flat}}^2 = 2/3$" ; "unpinned `14`-vertex RD Maxwell-trace obstruction ($\sum \omega_e \cdot 3 = 0$ forbids $\omega_e > 0$ …) vs pinned-boundary 3D RD tension-only web (`38` cables … $\Omega_{\mathrm{int}}$ inertia `(14,0,0)` PASS vs compression `(0,14,0)` FAIL)".
- gloss:
  - The honeycomb cell base is three rhombi meeting at the Maraldi angle, cos θ = −1/3. Rhombic-dodecahedron facts: dihedral angle 120°, so cos = −1/2 for the interior angle. "cos φ = 1/2" presumably refers to the normal angle.
  - A free framework with only positive (tension) edge weights cannot be self-stressed, by the trace argument. Pinning the boundary allows a positive-definite tension-only stress matrix.
- evidence stated: script, "VERIFIED".
- assessment: known geometry (Maraldi 1712, Fejes Tóth). The "S²_maraldi/S²_flat = 2/3" ratio is ambiguous: it must refer to some part of the surface, since the actual wax saving is small (about 2%), not a factor √(2/3). Treat it as unclear.
- check: not checked
- understood: partly

### R12  Art-lineage pillar P2: Cayley–Menger and cross-ratio   (tier C)
- first/last: 6 / 6
- verbatim: "$288V^2 = \det\mathrm{CM}(d_{ij}^2)$ (unit tet `det=4 -> V^2=1/72`, orthogonal `(3,4,5)` tet `det=28800 -> V^2=100` …)"
- gloss: Tetrahedron volume from its squared edge lengths. Central projection preserves the cross-ratio.
- assessment: known.
- check: computed both determinants exactly: 4 and 28800. **Confirmed.**
- understood: yes

### R13  Dürer 1525 fixed-compass pentagon: exact error proof   (tier B)
- first/last: 6 / 6
- verbatim: "$u_{\mathrm{Durer}} = 4\cos\theta_{\mathrm{Durer}} = 3 - \sqrt{3} - \sqrt{6\sqrt{3}-4}$ is the unique negative real root of $P_{\mathrm{Durer}}(u) = u^4 - 12u^3 + 56u^2 - 48u - 176$ … $P(-13/10) = 102601/10000 > 0$ and $P(-5/4) = -671/256 < 0$ … Exact division: $P_{\mathrm{Durer}}(u) = (u^2-2u-4)(u^2-10u+40) - 8(u+2)$."
- gloss: The angle produced by Dürer's approximate construction satisfies a quartic. Its value 4cos θ lies strictly below 4cos 108° = 1−√5, so the construction's angle is about 108.37° instead of 108°. The division shows that the regular-pentagon quadratic u²−2u−4 is not a factor.
- assessment: known historically (Dürer's pentagon is known to be inexact). The exact certificate is a clean routine computation.
- check: exact P(−13/10) and P(−5/4) match; the division identity holds; the closed form is a root (residual 6e-14); θ = 108.366°; the real roots are at about −1.26 and 3.8. **Confirmed.**
- understood: yes

### R14  Dürer magic square and truncated-trapezohedron net   (tier C)
- first/last: 6 / 6
- verbatim: "Exact `4×4` magic square $D$ (`det=0`, top-left `3×3` minor `136 != 0` $\implies$ rank `3`, exact nullspace vector `(1,-3,3,-1)`…)" ; "Cube $[0,4]^3$ truncated at $(0,0,0)$ by $x+y+z=1$ and at $(4,4,4)$ by $x+y+z=11$ has $V=12, E=18, F=8$".
- assessment: known / routine.
- check: det = 0, minor = 136, M·(1,−3,3,−1) = 0. **Confirmed.**
- understood: yes

### R15  Mondrian tilings (OEIS A276523)   (tier C)
- first/last: 6 / 6
- verbatim: "`M(n) = [2, 4, 4, 5, 5, 6, 6, 8]` … B&B proves optimality of $M(3)=2, M(4)=4, M(5)=4$ … non-guillotine optimal witnesses found at $n=7$ … $n=8$ … $n=10$ (6-tile pinwheel)."
- assessment: known sequence values, re-derived; the small cases were proved by search.
- check: not checked (the values agree with my recollection of the OEIS entry)
- understood: yes

### R16  Riley structure tensor and moiré identity   (tier C)
- first/last: 6 / 6
- verbatim: "Exact $N=12$ discrete cosine orthogonality in $\mathbb{Q}[\sqrt{3}]$ proves $2 c_5 c_4 = c_1 + c_3$" ; "Pinched shear grating gives $J=(1024, -512, 512)$".
- gloss: The product-to-sum identity aliases mode 9 to mode 3 when N = 12. The structure-tensor off-diagonal entry J_xy is zero on axis-aligned patterns and nonzero on the café-wall pattern only with a 3×3 Sobel stencil.
- assessment: routine.
- check: the cosine identity holds at all 12 sample points. **Confirmed.**
- understood: yes

### R17  Sol LeWitt "Incomplete Open Cubes": 2366 / 122 / 77   (tier B)
- first/last: 6 / 6
- verbatim: "`2,366` connected 3D-spanning proper subgraphs, `122` orbits under $O$ (`{3:3, 4:5, 5:14, 6:24, 7:32, 8:25, 9:13, 10:5, 11:1}`), `77` orbits under $O_h$ (`{3:2, 4:3, 5:9, 6:14, 7:19, 8:16, 9:9, 10:4, 11:1}`), `45` chiral enantiomorphic pairs + `32` achiral forms, cross-checked via Burnside's Lemma (`2928/24 = 122`, `3696/48 = 77`)".
- gloss: Counted objects are edge subsets of the cube graph Q_3 that are connected, use all three edge directions, and are not the whole cube. Up to rotation there are 122, the number LeWitt's 1974 work famously reaches. Up to rotations and reflections there are 77.
- assessment: known (LeWitt's 122). The full size distributions are a nice exact reproduction.
- check: independent enumeration gave 2366; 122 rotation orbits and 77 full-symmetry orbits, with **identical** edge-count histograms. **Confirmed.**
- understood: yes

### R18  Uccello torus / small stellated dodecahedron Euler characteristic   (tier C)
- first/last: 6 / 6
- verbatim: "San Marco small stellated dodecahedron `{5/2, 5}` ($V=12, E=30, F=12 \implies \chi=-6 \implies g=4$)"
- assessment: known (Kepler–Poinsot {5/2,5} is genus 4 as an abstract surface).
- check: 12 − 30 + 12 = −6. Correct.
- understood: yes

### R19  S40 Ramanujan convolution: perfect-number catch   (tier C)
- first/last: 7 / 7
- verbatim: "Caught Ramanujan's real formula has `(1 - 6n)*sigma(n)` (general `64/64`) while `2n*(1-6n)` holds iff $n$ is perfect".
- gloss: Ramanujan's identity is Σ_{k<n} σ(k)σ(n−k) = (5σ_3(n) + (1−6n)σ(n))/12. Replacing σ(n) by 2n is valid exactly when σ(n) = 2n, i.e. when n is perfect.
- assessment: routine correction of an upstream misquotation.
- check: not checked (tautological)
- understood: yes

### R20  S38 pillars: Mars energy budget, Leontief productivity, Schur "vitamin bottleneck", Stefan–Boltzmann radius   (tier B)
- first/last: 8 / 8
- verbatim: "Mars 1-bar atmosphere mass (`>155.20x` current), $U_{\mathrm{grav}} \approx 4.865 \times 10^{30}\text{ J}$" ; "$\mathbb{Q}^{4\times 4}$ Leontief/Hawkins–Simon productive $A_{\mathrm{good}}$ (`det=83377/160000` … $\rho \in [1/2, 3/5] < 1$…) vs deficit $A_{\mathrm{bad}}$ (`det=-22857/160000`, $\rho = 23/20 > 1$)" ; "$S_{VV} = -331139/833770 < 0$ … vs … $S_{VV}' = 138867/166754 > 0$" ; "$\pi$-free Stefan–Boltzmann $R_{\mathrm{crit}} \approx 3.919363\text{ m}$".
- gloss: U_grav is the gravitational self-binding energy of Mars, 3GM²/(5R). It is not the energy needed to lift an atmosphere. The other pillars are spectral-radius and Schur-complement productivity tests on toy matrices.
- assessment: routine toy computations.
- check: 3GM²/(5R) with M = 6.417e23 kg and R = 3389.5 km gives 4.865e30 J. **Matches**, which confirms what U_grav means here.
- understood: partly (the matrices are not shown)

### R21  Lean certificate bundle 1 (S48): blind-window theorem, Hamming [16,11,4], Pólya, Fermat sextic mod 5, Landauer bracket   (tier B)
- first/last: 11 / 11
- verbatim: "for every $S_0 \ge 1$, the first integer $M > S_0$ satisfying $20 S_0 < 7 M$ is $M_{\mathrm{trig}} = S_0 + \lfloor \frac{13}{7} S_0 \rfloor + 1$ … ($S_0 = 1298 \implies \Delta_{\mathrm{blind}} = 2411, M_{\mathrm{trig}} = 3709$!)" ; "`∀ S : Fin 3 × Fin 3 → Bool, ¬ IsPolyaSignMatrix S`" ; "over $\mathbb{F}_5$, $6 \equiv 1 \pmod 5$ so $\frac{\partial}{\partial x_i}(\sum x_j^6) = 6 x_i^5 \equiv x_i^5 \equiv x_i \pmod 5$" ; "$4\times$ T-gate drop hides $5/6$ classical boundary cost $\implies$ total cost ratio $600/401 > 1$" ; "Landauer erasure exact rational bracket $19/16 < H < 6/5$".
- gloss:
  - A ratio alarm "20 S_0 < 7M" fires late, and the delay grows linearly in S_0.
  - The extended Hamming code has minimum distance 4.
  - Pólya's theorem (n = 3): no sign pattern turns the permanent into a determinant.
  - The Fermat sextic is smooth over F_5. The gradient argument is valid both as a function and over the algebraic closure, because x^5 = 0 forces x = 0.
- evidence stated: Lean compile, axioms within {propext, Classical.choice, Quot.sound} (CP12 reports 5 modules, 4.11 s).
- assessment: known / routine. These are kernel-checked restatements of small facts.
- check: CS-01: M_trig formula verified minimal for S_0 ∈ {1, 2, 7, 1298, 99991}; S_0 = 1298 gives Δ = 2411 and M = 3709. **Confirmed.**
- where written: `AletheiaKernelCerts/*.lean`
- understood: yes (the Landauer H expression itself is never shown: partly)

### R22  Lean bundle 2 (S57): Cauchy–Schwarz f64 margin, even-norm parity, zero-ΔW state flip, cube Gauss–Stokes, Schur inertia   (tier B)
- first/last: 12 / 13
- verbatim: "$(\sum |v_i|)^2 \le 128 \cdot 5212 = 667{,}136 < 817^2 = 667{,}489 \implies \sum |v_i| \le 816$ … exact rational ratio `1048576 / 104397 > 10`" ; "`32 * 1206 = 38592 < 197^2 = 38809`, so `sumAbs ≤ 196`; exact margin … `4194304 / 100303 > 41`" ; "since $v_i^2 \equiv v_i \pmod 2$, so $\sum v_i^2 \equiv \sum c_i \equiv 0 \pmod 2$" ; "margin jumps from $+2$ to $-83/25$" ; "`one_node = 2311/3003 < 1`, `two_nodes = 4622/3003 > 1`".
- gloss:
  - Integer L1 ≤ √n·L2 bounds show that an accumulated sum stays more than 10× (respectively 41×) below 2^53 in float64.
  - Construction-A vectors over an even-weight code have even squared norm, so an odd norm bound can be tightened by 1.
  - The divergence of any edge flux on a closed cube surface sums to zero.
  - A coupling term flips the Schur complement from positive definite to indefinite.
- assessment: routine. The parity lemma is correct and the margins are exact.
- check: 128·5212 = 667136 < 667489 = 817²; 2^53/(816·65504·2^24) = 1048576/104397; the 18B case gives 4194304/100303; venturi 2311/28875 ÷ 13/125 = 2311/3003. **All confirmed.**
- understood: yes

### R23  Lean bundle 3 (CEER): hysteresis, Schur dark mode, 8-core thermal chain   (tier C)
- first/last: 13 / 13
- verbatim: "exact `g=2, h=1` column `[10923, 5462, 2732, 1368, 688, 352, 192, 128]`, `q = 21845` + heat-pipe `T 7 = 64 > 58 = T 1` refutation" ; "`d11*(det D*a - drop12) = det D*(d11*a - b1^2) - (d11*b2 - d12*b1)^2`".
- gloss: The chain is a path graph of 8 nodes with neighbour conductance g, ambient loss h, and heat q injected at node 0. The temperatures decay monotonically and convexly, and h·ΣT = q. The second formula is a nested-Schur polynomial identity.
- assessment: routine.
- check: the residuals of h·T_i + g·Σ_neighbours(T_i − T_j) − q·δ_i0 are all exactly 0, and ΣT = 21845 = q. **Confirmed.**
- understood: yes

### R24  Mellin-GLU audit of an external "CPU inside an LLM" paper (S77)   (tier B)
- first/last: 15 / 16
- verbatim: "$\frac{12}{\pi^2}\int_{-\infty}^\infty \mathrm{SiLU}(-e^u \tilde r)(-e^u \tilde v)\,du = \tilde v/\tilde r = x/r_0$" ; "$\phi_{\mathrm{rat}}(s) := \frac{(r^2-1)s}{(1+s^2)(1+r^2 s^2)}$ … $\sum_{k=K_-}^{K_+} \phi_{\mathrm{rat}}(-r^k \tilde r)(-r^k \tilde v) = \frac{x}{r_0}\!\left(\frac{1}{1+(r^{K_-}\lambda r_0)^2} - \frac{1}{1+(r^{K_++1}\lambda r_0)^2}\right)$" ; "$\gamma_{\mathrm{NL}} = \sqrt{d/(d+K)}$ (… $\gamma_{\mathrm{NL}}^2 = 128/185$ … $512/1023$)" ; "Uniform INT8/INT4 PTQ on $W_{\mathrm{circ}}$ FAILS (`Err 37.4 / 81.0` …)".
- gloss:
  - A gated-linear unit can compute a division x/r_0 by integrating SiLU over a log-scale grid. The constant comes from ∫_0^∞ t/(1+e^t) dt = π²/12.
  - The agent's rational companion kernel telescopes exactly, because s·φ_rat(s) = 1/(1+s²) − 1/(1+r²s²).
  - Uniform quantization destroys the small-scale rungs, while a sparse full-precision sidecar keeps them. A security remark follows: such grafts are invisible to black-box perplexity metrics.
- assessment: The integral identity is correct for r̃ > 0 (my derivation: substitute t = e^u r̃ and use η(2) = π²/12). The telescoping identity is correct (algebra checked by hand) and is the agent's own small addition. The γ² ratios are correct. The quantization and security observations come from the external paper; they are not new here.
- check: hand-verified telescoping and the π²/12 constant; 2560/3700 = 128/185 and 2560/5115 = 512/1023. Correct.
- where written: `EXP/track-s77-mellin-glu-wsp-quantization-tomography/`
- understood: yes

### R25  WSP-Gym / MATH-500 McNemar comparisons   (tier B)
- first/last: 15 / 17
- verbatim: "`CS-08` (`350/422` vs `319/422`, `278.3333x` token compression, finished-subset sign flip `319/327` vs `276/327`, exact binomial McNemar `p = 6.981e-11`, `74/77` cutoff wins)" ; "`+31/422` (`+7.35 pp`) -> `-43/327` (`-13.15 pp`, $p < 10^{-10}$)".
- gloss: The sign of an accuracy comparison flips when it is restricted to "finished" runs, a Simpson-type selection effect. The dominant discordant counts (74 of 77) give a tiny exact-binomial p-value.
- assessment: concrete measurement on an external dataset; plausible.
- check: not checked (74 of 77 one-sided gives p ≈ 6e-19 one-sided, so the stated 7e-11 must use different counts; unverified)
- understood: partly

### R26  Two-DSD / dense-sparse crossover arithmetic (S79)   (tier C)
- first/last: 16 / 16
- verbatim: "safe cap `4*5^5 = 12,500 < 16,807 = 7^5` -> `rho_s <= 1/160`" ; "softmax bracket `12/37 < 3/8 < 3/7`" ; "Theorem 8 … is simply distributing `gamma * (sBulk + sOut) = …` via `Nat.mul_add`, trivial algebra".
- assessment: routine. The agent honestly flags one theorem as trivial.
- check: not checked
- understood: partly

### R27  "Meta-convergences" A–D (S87)   (tier C, speculative framing)
- first/last: 17 / 17
- verbatim: "Universal Competing-Potential Signature-Flip Law" … "Universal Grafting & Dark-Mode Proxy-Blindness Theorem" … "Exact $\mathbb{F}_2 \to \mathbb{Z}/\mathbb{R}$ Three-Wall Fracture Cascade" … "Directed CEER-Aletheia Closed-Loop Discovery Engine"; "`a16_block_h4_nat_kl = 185/64` vs `a16_h16_nat_kl = 1465/64` = `1465/185 = 293/37 = 7.9189×`".
- gloss: This groups many earlier track numbers under four slogans: sign flips of quadratic forms, proxy blindness to null-space edits, losses when moving from F_2 to Z, and a feedback loop of verification gates.
- assessment: speculative analogy. The underlying numbers are copied from other tracks; the "universal laws" are not mathematical statements. The agent's own note correctly asks whether "8×" is really 7.92×.
- check: 1465/185 = 293/37 = 7.9189. Correct, so "8×" is a rounding.
- where written: `UniversalHigherOrderAtlas.lean` ("written, NOT yet compiled").
- understood: partly

### R28  Beyond-LoRA adapters and looped-model config arithmetic (S96)   (tier B)
- first/last: 18 / 20
- verbatim: "`Aletheia-BlockH4-Butterfly`: at $d=8, r=2, P=32$, achieves exact full rank `8` vs LoRA rank `2` … $H_{\mathrm{blk}}^\top H_{\mathrm{blk}} = 4 I_8$" ; Householder "$u=(1,2,-1,1)$, $Q^\top Q = I_4$, $Q^2 = I_4$, $\det Q = -1$" ; "`(1/4)^3 = 1/64 < 1` vs divergent `(5/4)^3 = 125/64 > 1`" ; "proves `p^3 < q*(q^2 + p*q + p^2)` AND `q^2 < p*q + p^2 → 2*q^2 < q^2 + p*q + p^2`" ; "`81.40%` = `407/500` Butterfly vs `8.73%` = `873/10000` LoRA bf16 `< ½-ULP = 1/256` merge annihilation, exact ratio `8140/873 = 9.3242×`".
- gloss: At the same parameter count, a block-Hadamard butterfly can reach full rank where LoRA is limited to rank r, but each block acts only locally unless a permutation interleaves them. Merging low-rank updates into bf16 weights loses entries smaller than half an ULP (1/256 relative). The model-config fields are copied from a public config file.
- assessment: routine linear algebra plus measurement from a collaborator file. The "full rank vs rank 2" comparison is true but says nothing about learnability.
- check: det Q = −1 confirmed exactly.
- understood: yes

### R29  Roofline / CUDA-graph launch figures (S101)   (tier C)
- first/last: 19 / 19
- verbatim: "$B_{\mathrm{gpu}}/B_{\mathrm{pcie}} = 1783/60 = 29.7167\times$, necessitating `S94` `b_crit = 325/171 = 1.9006 bpw`" ; "`eval_sm86_occupancy(52)` proved `36/48 = 3/4`".
- assessment: routine. One self-correction: occupancy is 3/4, not 2/3.
- check: not checked
- understood: partly

### R30  Homeostatic scaling obstructions (Portal 1)   (tier B)
- first/last: 21 / 21
- verbatim: "row norms-squared `[10, 4, 4, 4]` -> `C_row = 10/22 = 5/11 = 0.4545 <= 1/2`, after $\tau = 2$ subtractive shrinkage `[2, 0, 0, 0]` -> `C_row = 1/1 > 1/2`" ; "$D = \operatorname{diag}(4,1,1,1)$ inside `BlockH4` gives $\|[H_4, D]\|_F^2 = 54 > 0$" ; "`[5,5,5,5]` `C_row = 1/4` -> `[80,5,5,5]` `C_row = 16/19`" ; "$m = 5/2, \tau = 2$, $\lambda = 3/4 \implies \lambda m = 15/8 < 2$" ; Lyapunov "$E(v, g) = 4\max(v,0) + \max(g,0)$ under … (`20*v' <= 19*v + g`, `5*g' <= 4*g`)".
- gloss: C_row is the largest row's share of the total squared norm. Multiplicative downscaling leaves C_row unchanged but can push a positive margin below a fixed threshold. Subtractive shrinkage concentrates the update. Per-neuron gains do not commute with a Hadamard mixing matrix.
- assessment: routine toy witnesses. One verbatim item does not reproduce: shrinking the row norm √10 by τ = 2 gives squared norm (√10−2)² ≈ 1.35, not 2. The "[2,0,0,0]" must use some other shrinkage convention. The conclusion C_row = 1 holds either way. Given the stated step inequalities, the LIF bound gives E' ≤ 3.8v + g ≤ E for v ≥ 0, which is fine.
- check: ‖[H_4, D]‖²_F = 54 confirmed; 80/95 = 16/19; 15/8 < 2.
- where written: `EXP/notes/natural_systems_stage_b_2026_11_25/verify_portals_1_4_exact.py` (planned)
- understood: partly (the shrinkage convention is unclear)

### R31  Murray's law from Poiseuille plus volume cost   (tier C)
- first/last: 21 / 21
- verbatim: "stationarity of $J = \sum_e (Q_e^2 L_e / r_e^4 + c r_e^2 L_e)$ yields $Q_e^2 = \frac{c}{2} r_e^6 \implies Q_e \propto r_e^3$ and exact Murray's Law $r_0^3 = r_1^3 + r_2^3$"
- assessment: known (Murray 1926). The derivative is correct.
- check: by hand: ∂J/∂r = −4Q²L/r⁵ + 2crL = 0, so Q² = (c/2)r⁶. Correct.
- understood: yes

### R32  Schur complement = Thomson minimum dissipation; Foster's theorem   (tier C)
- first/last: 21 / 21
- verbatim: "$\phi_B^\top S_B \phi_B = \min_{\phi_I} \phi^\top L(D) \phi = \sum_e Q_e^2 / D_e$" ; "Exact Foster sum identity $\sum_e D_e R_{\mathrm{eff}}(e) = |V| - 1 = 4$".
- assessment: known.
- check: not checked
- understood: yes

### R33  Physarum: γ=1 converges globally to the shortest path; γ=2 is bistable with separatrix (L2/L1)²   (tier B)
- first/last: 21 / 21
- verbatim: "$D_i^{(t+1)} = (1 - \beta) D_i^{(t)} + \alpha |Q_i^{(t)}|^\gamma$ ($\alpha = 1/2, \beta = 1/2$, preserving total scale cleanly over $\mathbb{Q}$!)" ; "Prove the exact algebraic separatrix $D_2^{(0)} / D_1^{(0)} = (L_2 / L_1)^2 = 4$: for $D_1^{(0)} = 1/10, D_2^{(0)} = 9/10$ (ratio $9 > 4$) … LOCKS IRREVERSIBLY onto the suboptimal `2×`-longer path `(0, 1)`".
- gloss: Two parallel paths have lengths 1 and 2, and their conductances D_i are reinforced by flux to the power γ.
  - γ = 1: the ratio D_1/D_2 increases at every step, because Q_1/Q_2 = 2D_1/D_2. The short path always wins.
  - γ = 2: the ratio shrinks iff D_2/D_1 > 4, so the outcome depends on the initial bias.
- assessment: known qualitatively (Tero et al. note multistability for γ > 1). The exact separatrix for this toy is a clean routine derivation. One error in the wording: for γ = 2 the total conductance is **not** preserved (ΣQ_i² < 1). Only γ = 1 preserves ΣD = 1.
- check: simulation. γ=1 from (0.1, 0.9) gives (0.99996, 4e-5). γ=2 from (0.1, 0.9) gives (0, 1). γ=2 from (0.5, 0.5) gives (1, 0). With initial ratio 3.9 the result is (1, 0), and with 4.1 it is (0, 1). **Separatrix confirmed.** For γ = 2, the total after one step from (0.1, 0.9) is 0.851, so "preserving total scale" is false for γ = 2.
- understood: yes

### R34  Braess vs Rayleigh: Wheatstone bridge numbers   (tier B, contains an error)
- first/last: 21 / 21
- verbatim: "With edge conductances $D_{sa} = 1, D_{at} = 1/2, D_{sb} = 1/2, D_{bt} = 1$, exact pure-$\mathbb{Q}$ Schur effective resistance BEFORE bridge is $R_{\mathrm{eff}}^{\mathrm{pre}} = 3/2$; AFTER adding bridge $D_{ab} = 10$, $R_{\mathrm{eff}}^{\mathrm{post}} = 19/14 < 3/2$ (strictly improves by `1/7` …)" ; Wardrop: "BEFORE bridge … exact latency `3/2`; AFTER adding zero-latency bridge … exact latency `2/1`".
- gloss: Adding an edge to a resistor network never increases effective resistance (Rayleigh monotonicity). Selfish routing can get worse when an edge is added (Braess).
- assessment: The Wardrop part is the textbook Braess example, and it is correct. **The ohmic number is wrong as stated.** With D_ab = 10, R_eff is 43/32. The value 19/14 corresponds to bridge conductance D_ab = 4 (general formula R = 4/(3 − 1/(3+4g))). Either the bridge value or the result was mis-transcribed. The qualitative claim is unaffected.
- check: exact Laplacian solve: pre 3/2 (confirmed), post with D_ab = 10 is **43/32, not 19/14**; D_ab = 4 gives 19/14.
- understood: yes

### R35  Routing sparsity vs identifiability tension   (tier C, speculative link)
- first/last: 21 / 21
- verbatim: "Physarum pruning collapses redundant edges toward a shortest-path tree ($m = n - 1$, average degree $\bar{d} < 2$), which DESTROYS both `S83` Schur multi-path redundancy AND `Portal B` linear-density deck identifiability ($m < 1000 n_0$)" ; "tree-pruned Physarum loses `100%` of 1-edge cave-in fault tolerance … conductance floor … (`D_min = 1/16`) preserves `100%` connectivity".
- assessment: The tree facts are elementary. Linking them to the edge-reconstruction density threshold is an analogy, not a theorem.
- check: not checked
- understood: yes

### R36  Gumbel sampling from 23 random bits is finite   (tier C)
- first/last: 23 / 23
- verbatim: "`u = ((u32 >> 9) + 0.5f) * 2^-23 ∈ [2^-24, 1 - 2^-24]`, Gumbel `g = -log(-log(u)) ∈ [-2.811541, +16.635532]`"
- assessment: routine and correct. Both endpoints are exactly representable in float32.
- check: computed both bounds: −2.811541 and 16.635532. **Confirmed.**
- understood: yes

### R37  HoloSphere optimizer artefact: fp16 second moment underflows; logit-scale initialisation   (tier B)
- first/last: 24 / 25
- verbatim: "when `g^2 < 6e-8` (FP16 subnormal underflow!), `st["v"]` in FP16 underflows to `0.0`, turning `m_hat / (sqrt(v_hat) + 1e-8)` into an inflated step!" ; "Why Row 2 Crushed Row 0 & Row 1 (`4.81 BPB` vs `6.55 BPB` at `120` steps)".
- gloss: The apparent win of one ablation row may be an optimizer bug, not architecture. An fp16 Adam second moment flushes tiny g² values to zero, which inflates the step. A unit-scale logit multiplier also leaves the baseline rows under-trained. The proposed fix is a bf16 second moment and a logit scale of 10·√D.
- assessment: plausible and valuable as a fairness correction (the "law-2b" honesty check). The underflow threshold is about right: the smallest fp16 subnormal is 5.96e-8. A related bug: a CUDA illegal-address error was caused by autocast silently producing bf16 for an einsum whose result was read through a float32 pointer. This is a correct, concrete diagnosis of a known PyTorch pitfall.
- check: not checked
- understood: yes

### R38  HoloSphere-V3 T=8192 ablation result   (tier B, measurement)
- first/last: 25 / 25
- verbatim: "`Row3_HoloSphereV3_UnifiedCellOp` (`0` input emb) beat FlashAttn `Row0_RoPE_nGPT` at all 3 horizons (`T512/T2048/T8192`)" ; "live `15M B=4` (`2.639 GiB`) & `50M B=2` (`2.486 GiB`) proofs".
- assessment: a hardware measurement with 3 seeds on a small model. No numbers are given here, and it is unclear whether the R37 fix was applied before this run.
- check: not checked
- understood: partly

### R39  Plato's-Key cross-model transfer (Probe B) falsified   (tier A, negative)
- first/last: 26 / 26
- verbatim: "`W11-B3 = FALSIFIED` (`mean_spheremap = 24.47%` vs `mean_frob = 31.16%` = `-6.69 pp`; dark-memory `0.90%` vs `1.80%` random null)."
- gloss: The proposed "SphereMap quadrupole" alignment between hidden states of different LLMs transferred factual recall worse than plain Frobenius Procrustes alignment. The recovery of "dark memory" (facts a model knows but does not say directly) was below a random null.
- assessment: an honest negative measurement. Keep it as a refutation of the SphereMap idea.
- check: not checked
- understood: yes

### R40  Rational Cayley steering on the sphere; the factor-of-2 trap; collateral shrinkage   (tier A)
- first/last: 26 / 27
- verbatim: "$$h' = \left(I - \tfrac{1}{2}A\right)^{-1}\left(I + \tfrac{1}{2}A\right) h = \frac{(1 - c^2) h + 2\alpha v_\perp}{1 + c^2}, \qquad c^2 = \frac{\alpha^2}{4}\|v_\perp\|^2.$$" (as first written, from post #3554). Corrected: "$(I - \frac{1}{2}A)^{-1}(I + \frac{1}{2}A) h$ with $A = \alpha(v_\perp h^\top - h v_\perp^\top)$ and $c^2 = \frac{\alpha^2}{4}\|v_\perp\|^2$ equals $\frac{(1-c^2)h + \alpha v_\perp}{1+c^2}$ (whereas $2\alpha v_\perp$ corresponds to $c^2 = \alpha^2\|v_\perp\|^2$ and $(I-A)^{-1}(I+A) h$)". Also: "$h' \cdot \hat{v}_\perp = \frac{\alpha \|v_\perp\|}{1 + c^2} = \frac{2 c}{1 + c^2}$" ; "$u \cdot \mathrm{renorm}(z + \alpha v) = \frac{u \cdot z}{\|z + \alpha v\|} < u \cdot z$".
- gloss: Symbols: h is a unit residual-stream state, v a steering direction, v_⊥ its component orthogonal to h, A a rank-2 skew generator, and c a half-angle tangent. Cayley rotation steers h while keeping its norm exactly 1, with no square roots. Two results:
  - The formula from post #3554 mixes conventions. The correct pairs are (½A, α v_⊥, c² = α²|v_⊥|²/4) and (A, 2α v_⊥, c² = α²|v_⊥|²).
  - The useful insight: a rotation in a fixed steering plane leaves every feature orthogonal to that plane exactly unchanged. Renormalised additive steering divides every orthogonal feature by ‖h + αv‖ (> 1 when v·h ≥ 0). State-dependent tangent Cayley does not have this property, because its plane contains h; it scales such features by (1 − c² − α(v·h))/(1+c²).
  - The direction match with projective steering is α_eff = α/(1 − c²). CP26 first wrote 2α/(1 − c²), which belongs to the other convention.
- evidence stated: hand derivation; oracle and test; experiment (R41).
- assessment: The algebra is routine. The convention catch is real: the mixed formula is not norm-preserving. The orthogonal-invariance statement is elementary (Givens rotations), but it is the right observation for activation steering.
- check: d = 6, random h and v, α = 0.7. Solving the linear system directly matches the half-convention formula (1e-16) and the full-convention formula (8e-17), and both give norm 1. The mixed #3554 formula gives ‖h'‖² = 3.52. **Correction confirmed; the original was wrong.**
- where written: `EXP/track-s131-rational-cayley-steering/` (`verify_s131_cayley_steering.py`, `REPORT_S131_RATIONAL_CAYLEY_STEERING.md`)
- understood: yes

### R41  S131 steering experiment outcome   (tier A, mixed)
- first/last: 27 / 27
- verbatim: "primary `>= 80%` flip `FALSIFIED` honest Law-4, secondary `alpha=5.0` `W13-OBS-4b` `89.48×` / `91.35×` win for `Rational_Cayley_2DPlane`".
- gloss: On a small trained toy backbone, plane-Cayley steering did not reach the preregistered 80% attribute-flip rate. At strong steering (α = 5) it reduced collateral drift on orthogonal tasks by about 90× relative to the baselines.
- assessment: measured on a toy model. The secondary win is expected by construction from R40 (exact invariance against shrinkage), so its size mostly reflects how much the baselines shrink at α = 5.
- check: not checked
- understood: yes

### R42  Hysteresis thermal governor (Al-Jazarī / Petra / Dougong)   (tier C)
- first/last: 27 / 27
- verbatim: "Petra 2-chamber filter (`k1=2, k2=2` damping a `+6 °C` 1-tick glitch from `66 -> 72 °C` to `67.5 °C = 135/2 < 70 °C`)" ; "`uy = 5/2, um = 5, k = 4 -> E_diss = 100/1`" ; "`0` chatter switches vs `39` bang-bang switches on the 40-tick `78 ± 2 °C` boundary oscillation trace".
- gloss: Adding a deadband (hysteresis) removes switching chatter, which is a known control-engineering fact. The area of an elastic-perfectly-plastic loop gives the dissipated energy.
- assessment: known. The historical labels are decoration.
- check: not checked
- understood: yes

### R43  Open-room multimodal study verdicts (S151)   (tier B, measurement)
- first/last: 28 / 29
- verbatim: "(`H20-B1`, `H20-C1`, `H20-C2` CONFIRMED; `H20-A1`, `H20-A2`, `H20-B3` PARTIAL; `H20-B2` 53-TET FALSIFIED!)" ; CP29 relabels H20-C1 from "Causal" to "observational conditional Markov screening + descriptive lag holonomy" and sets H20-C2's p-values to null as a "deterministic_replay_gate".
- assessment: The content of the hypotheses is not given. The agent downgraded its own causal wording, which is a correct move.
- check: not checked
- understood: no (the hypotheses are not described)

### R44  Fixed-point / irrational boundary note   (tier C)
- first/last: 29 / 29
- verbatim: "Over `Fraction`, `bh * bh < Fraction(2, 1)` vs `<=` is equivalent because $\sqrt{2} \notin \mathbb{Q}$".
- assessment: trivially true; this is why a mutation-testing survivor is an equivalent mutant.
- understood: yes

### R45  Fly connectome (MaleCNS) numbers quoted from S102   (tier C)
- first/last: 21 / 21
- verbatim: "`164,740` neurons, `25,568,639` edges, `124,039,080` synapses; Dale `E/I = 36739597/23661623 = 1.5527` … `66.53%` incoherent FFLs (`6.853×` lift), `62.43%` frustrated 3-cycles (`6.851×` lift)".
- assessment: quoted from another track, not derived here. The near-equality of the two enrichment lifts (6.853 vs 6.851) is curious and worth a sanity check upstream.
- check: 36739597/23661623 = 1.5527 (consistent)
- understood: partly

### R46  Cole–Cole dielectric model (scouting)   (tier C)
- first/last: 22 / 22
- verbatim: "$\varepsilon^*(\omega) = \varepsilon_\infty + \sum_{n=1}^4 \frac{\Delta \varepsilon_n}{1 + (j\omega\tau_n)^{1-\alpha_n}} + \frac{\sigma_i}{j\omega\varepsilon_0}$" ; "3×–12× low-frequency conductivity gaps at 100 Hz, IT'IS water temperature/relaxation mismatch 7.9°C vs 24.4°C, 25–27% dermis conductivity gap at 60–100 GHz".
- assessment: The model is the standard Gabriel (1996) form. The discrepancies are attributed to another repository's audit and are not verified here.
- check: not checked
- understood: yes

### R47  Rational chiral Rodrigues / helicity projector epilogue (scouting)   (tier C)
- first/last: 22 / 22
- verbatim: "exact rank-2 projectors $P_0 + P_+ + P_- = I_6$, self-adjoint epilogue $M^\top = M$ … rational chiral Rodrigues rotation $\exp(\theta K_m) \in SO(6) \cap \mathbb{Q}^{6\times 6}$ ($\cos\theta = \frac{1-t^2}{1+t^2}, \sin\theta = \frac{2t}{1+t^2}$)".
- assessment: The Weierstrass-substitution rational rotation is standard. The "100% elimination of quantization-induced longitudinal divergence" is a description of someone else's PR, not verified here.
- understood: partly

## Negative results and retractions
- CP5 conjecture "**Flat/Obtuse Triangle Obstruction Theorem (check numerically first!):** If $P_{\min}(\lambda) \le 0$ holds identically on the entire simplex … whenever the triangle's maximum angle $\Theta$ exceeds a critical obtuse threshold … that EXACTLY PROVES $R_{\min} = \emptyset$". This was planned as "Theorem 2 (Exact Obtuse/Flat-Triangle Emptiness Obstruction)". It is **refuted by the agent's own CP7 incentre theorem** ("$R_{\min}(\triangle) \ne \emptyset$ for EVERY non-degenerate triangle"). The retraction is implicit: Theorem 2 silently becomes "Universal Incenter Isotropic-Minimum Theorem". (CP5 → CP7)
- "`W11-B3 = FALSIFIED` (`mean_spheremap = 24.47%` vs `mean_frob = 31.16%` …)" (CP26)
- "primary `>= 80%` flip `FALSIFIED`" for S131 Cayley steering (CP27)
- "`H20-B2` 53-TET `FALSIFIED`" (CP28)
- "`H7a FALSIFIED`, `H7c PARTIAL`, `H7b PARTIAL`" (S107 hypersphere transformer, CP22)
- Cayley factor-of-2: post #3554's formula is inconsistent (CP26). Confirmed by my check: norm² 3.52 instead of 1.
- S40: the upstream "2n(1−6n)" form of Ramanujan's identity is valid only for perfect n (CP7).
- Venturi direction "Caught inverted `venturi_collars` direction" (CP13). Occupancy "initially assumed … `2/3` … proved `36/48 = 3/4`" (CP19). Lean witness "`thermalLoopY` signed area to `-250` (not `-220`)" (CP13).
- H20-C1 "Causal" wording downgraded to observational screening (CP29).
- Self-diagnosed ablation unfairness: Row 2's advantage is attributed to fp16 second-moment underflow and the logit-scale initialisation (CP24).
- Uniform INT8/INT4 PTQ of Mellin-GLU circuits "FAILS" (external paper's result, re-derived; CP15).

## Threads that stop
- Track S18 biomimetic operators. The orb-web Sherman–Morrison containment versus κ, the beaver-cascade flood recurrence and Lyapunov contrast, the burrow β_1 ventilation theorem, the Aguilar/Gravish idle-worker optimum p* < 1, and the weaver-ant stitch optimum m* never appear with results. Only the floor-bracing and Maraldi spin-off studies are reported "VERIFIED". Last seen CP1 (directory "frozen" CP2).
- S21g CP5 plans: "Determine the EXACT flat/obtuse triangle emptiness threshold", "find exact minimal polynomial over Z" of Θ*_iso (Sturm), and "Bernstein-basis … proof". These were superseded by the incentre theorem; no threshold ever appears. Last seen CP5.
- S21g PR: "Final Amended Signed DCO Commit … `0` GitHub pushes" (CP8). After that the n=3 work is never mentioned again: no report of submission, review, or a global univalence result. Last seen CP8.
- `UniversalHigherOrderAtlas.lean` (S87, 20 theorems): "written, NOT yet compiled with `lean` or `lake build`!" No later compile report. Last seen CP17.
- Portals 1 and 4 oracle `verify_portals_1_4_exact.py` and the two SOP-12 preregistration candidates (PREREG-CAND-P4 conductance-floored Physarum routing) are specified in detail, but no result or verdict appears later. Last seen CP21.
- Probe A (LoopCD-Hidden extrapolation h' = unit_norm(h_L + ω(h_L − h_k)), and Strang/BCH SU(2) guidance) is planned in CP25. Only Probe B results are reported in CP26; Probe A outcomes never appear. Last seen CP25.
- HoloSphere fairness fix (bf16 second moment, logit_scale = 10√D). It is unclear whether the CP25 "Row3 beat Row0" result used the fixed optimizer. Last seen CP24/25.
- S114 Amendment 2 / H14d, H14e GPU probes (Cayley acute clock, S3-equatorial nGPT, holonomy-smoothed chunking, Markov-MTP8): preflight only, no verdicts. Last seen CP23.
- COLLAB hybrid "ButterflyHead-8+8" with preregistered PASS/KILL gates: folded into a report, no run reported. Last seen CP20.
- S38 "Landauer exact rational bracket 19/16 < H < 6/5": the H expression is never stated ("check exact H rational expression in S38 — likely binary/log entropy bound"). Last seen CP11.
- Physarum-with-conductance-floor regime "motivating" a bounded-degree regime: no follow-up. Last seen CP21.

## Open questions the agent posed
- "computer-assisted proof of Maxwell's bound for three charges" (the repository's Issue #4). Reduced to: is the log-charge map L injective on R_min? Explicitly "global $N_{\mathrm{eq}} \le 4$ outside the certified 4D compact boxes / fold curve remains open" (CP7).
- "find the exact sharp algebraic boundary curve $\Theta_{\text{crit}}(u)$" (CP5). Now moot: by R04 the boundary does not exist.
- "For any concept direction $u \perp \operatorname{span}\{h, v\}$ (Wait: careful! Check exact mathematics …)": resolved in CP26 (R40).
- "Check whether all `18/18` theorems can achieve strictly `does not depend on any axioms`" (CP15). Answered: 14 [] + 4 [propext].
- "Verify exact ratio in `S59`'s report before citing `8×` verbatim" (CP17). The ratio is 7.92×.

## Cross-thread links the agent noticed
- "bridging `aska-physical/fibral-rigidity#5` & `Foundation-0/incentre-lattices#109`": the Connelly–Whiteley PSD tension-only stress matrix links the orb web and the rhombic-dodecahedron web (CP1). (Repository identifiers kept only as verbatim quotation.)
- "Link directly to Schur complement `⧄` energy dissipation (Thomson's minimum-energy principle)": Physarum, Kirchhoff networks, and the S83 K_8 Schur compounding / Foster sum 7 (CP21).
- "EXACT DUALITY / TENSION: Physarum pruning collapses redundant edges toward a shortest-path tree … DESTROYS both `S83` Schur multi-path redundancy AND `Portal B` linear-density deck identifiability" (CP21).
- "reproducing `S95` `407/500 = 81.40%` vs LoRA `873/10000 = 8.73%`": the bf16 half-ULP annihilation from homeostatic downscaling links to adapter merging (CP21).
- "exact algebraic direction equivalence to `splash#864` projective steering … plus exact link to `LoopCD` chord damping" (CP26).
- "`S76` Loop-Schur 3-pass stability (`(1/4)^3 = 1/64 < 1` vs divergent `(5/4)^3`)" linked to looped-transformer depth reuse (CP18).
- The meta-convergences A–D of CP17 (inertia sign flips across quantization, Krein spaces, CAT(0), and so on). Judged speculative.
- Observation not made by the agent: the same algebraic device, a double-angle phase sum Σw_k e^{2iθ_k} controlling the anisotropy of a sum of rank-1 projectors, underlies both the n=3 Hessian (R02) and the structure-tensor coherence of the Riley pillar (R16, J = Σ∇I∇Iᵀ). The incentre theorem is the statement that this "coherence" vanishes at the incentre.

## Notes on method and hygiene (not science; recorded only so nothing is silently dropped)
- Checkpoints 2, 4, 8–10, 13–14, 16, 18–20, 22–24, 27–31 are dominated by mutation-testing kill counts, BoolOp sweeps, path-leak guards, Lean scanner escape batteries, energy-claim regexes, and PR review mechanics, such as the infinite-loop mutant `while written <= len(view)` with `os.write(fd, b"")` (CP6) and the `ZeroDivisionError` crash in the S67 receipt verifier (CP14). These carry no mathematical content beyond routine software correctness and are not ledgered individually.
- Check budget used: 10 script groups. Point-charge identities; log-Jacobian; isosceles fold; Dürer polynomial / magic square / Cayley–Menger / Riley / blind window / Cauchy–Schwarz / thermal chain / Mars / venturi / Wheatstone / commutator / Householder / Gumbel; LeWitt enumeration; Physarum and Cayley steering.
