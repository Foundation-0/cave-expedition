# Referee digest: the "gravity-probe" agent's memory summaries (parts 1 and 2)

Scope note: only the physics and mathematics are reported (gravity, relativity, astrophysics, exact arithmetic,
and the mathematics of the agent's later side-projects). Lines about file handling, sandboxing, mutation testing,
hashes, commits and software hardening are skipped without description. Names of collaborators, handles,
organisations and repositories are omitted; the human is "the PI". Formulae are copied verbatim from the
pack; my restatements are under "gloss".

## Agent summary

- Role: a long-running research agent first assigned to probe a modified-gravity repository (AeST = "aether
  scalar-tensor" relativistic MOND theory) with exact-arithmetic instruments. From checkpoint 3 on it was
  re-tasked repeatedly: graph-theoretic "holographic" theorems, quantum-interference theorems, warp-drive
  (Alcubierre/Natário) energy-condition tomography, then mostly ML/quantization/silicon audits, history-of-
  mathematics "heritage engines", and a linear-programming time-cut result.
- Date range: 2026-11-21T00:03Z (checkpoint 1) to 2026-11-26T18:27Z (checkpoint 48). 47 checkpoints in the
  pack (checkpoint 17 absent).
- Research threads:
  1. AeST linear perturbations: Helmholtz screening law, Hamiltonian Schur-complement theorem, slow manifold,
     galaxy-catalog threshold fits (cp 1 only; never revisited).
  2. Witness/Zeno decoherence model: N^3 centre-of-mass scaling, k^4 tidal rate, exact 16x16 Lindblad Schur
     complement and exceptional point (cp 1, 4).
  3. Finite-graph Dirichlet-to-Neumann ("boundary double-Schur") holonomy theorems and complex-phase edge
     severing / two-phase Green's-function tomography (cp 3-5).
  4. Multi-slit Sorkin hierarchy and Werner-state eraser/CHSH unification (cp 4-5).
  5. Exact-Q general relativity: ADM constraints, Alcubierre/Natário warp metrics, Hawking-Ellis type IV
     obstructions, S-lemma observer-robust energy conditions, boosted positive-energy shells (cp 18-19);
     one black-hole-shadow number (cp 21).
  6. ML mathematics: top-p truncation extinction theorem, RL score-centering identities, conformal prediction,
     weight-edit algebra, circular predictive coding (cp 2, 6, 9-11, 29).
  7. Lattice quantization mathematics: E8 / Hadamard-rotated E8 isometry, [16,11,4] code lattice (cp 12-14,
     19, 25, 27).
  8. "Heritage" exact operators from medieval Islamic astronomy/mathematics (cp 31, 44).
  9. Complete-graph epistemic mesh (effective resistance on K8), matrix-multiplication exponent forensics
     (omega_F = 9/4), external-paper digests, fly connectome counts, silicon anomaly hunts (cp 30-43).
  10. Adjacent-rectangle time-cut LP duality with a crossing threshold N_min = 18 (cp 46-47).

## Results ledger

### R01  AeST: exact non-local Helmholtz pressure law and scale-dependent self-gravity   (tier A)
- first / last checkpoint: 1 / 1
- verbatim: "Eliminating fast $(\chi, Z)$ in constrained linear AeST ($\mathcal{F}=(2-K_B)\lambda_s\mathcal{Y}-\mathcal{K}(\mathcal{Q})$) yields the exact non-local Helmholtz pressure law $(M_{\mathrm{scr}}^2-\nabla^2/a^2)\delta P = c_a^2 M_{\mathrm{scr}}^2\delta\rho$ ($M_{\mathrm{scr}}^2 = \mathcal{K}'' Q^2(1+\lambda_s)/(2+K_B\lambda_s)$), giving exact scale-dependent self-gravity $G_{AA}(k/a)/\widetilde G = [\mathcal{K}'' Q^2(1+\lambda_s) - (2-K_B)\lambda_s (k/a)^2]/[\mathcal{K}'' Q^2(1+\lambda_s) + (2+K_B\lambda_s)(k/a)^2]$."
- gloss: In the linearised AeST theory (Skordis-Zlosnik), integrating out the fast fields chi (scalar
  perturbation combination) and Z leaves a screened (Yukawa/Helmholtz) relation between the AeST-fluid pressure
  perturbation delta P and density perturbation delta rho, with screening mass M_scr. K'' is the second
  derivative of the free function K(Q), Q the background scalar velocity, K_B and lambda_s theory constants, a
  the scale factor, k comoving wavenumber, c_a an effective sound speed. The effective self-gravity of the AeST
  component, G_AA, equals Newton's G-tilde at k -> 0 and tends to -(2-K_B)lambda_s/(2+K_B lambda_s) < 0 (for
  K_B < 2, lambda_s > 0) at large k, crossing zero at (k/a)^2 = K''Q^2(1+lambda_s)/((2-K_B)lambda_s).
- evidence stated: SymPy derivation (zero symbolic residual), audit AUDIT-011 "VERIFIED N2".
- assessment: new computation in an established theory (plausible; the form is what one expects from
  eliminating a massive field). The physical claim of UV "anti-gravity" is model-internal.
- check: numeric: at lambda_s = 0 the formula reduces to M0^2/(M0^2+k^2) with M0^2 = K''Q^2/2 (matches R03);
  large-k limit equals -(2-K_B)lambda_s/(2+K_B lambda_s) (e.g. -0.3636 at K_B=0.4, lambda_s=0.5). Consistent.
  Derivation itself not re-done.
- where written: probe 1 in the gravity probes directory (`probe1`), later a pull request to the gravity
  repository (cp 2).
- understood: partly (internal consistency checked; derivation not reproduced).

### R02  AeST Hamiltonian Schur-complement theorem: UV stability is self-repulsion   (tier A)
- first / last: 1 / 1
- verbatim: "Eliminating $(\chi, p)$ from Minkowski $H_2(\chi, p, P)$ ($P=-2D$) yields $\min_{(\chi,p)} H_2 = \frac12 S_P P^2 \equiv -(G_{AA}(k)/\widetilde G)\frac{P^2}{8k^2} = -(G_{AA}/\widetilde G)\frac{D^2}{2k^2}$ (zero symbolic residual). Thus $r_{\mathrm{zero}}/\mu^2 \equiv 1$: Skordis–Zlosnik's UV stability ($\Delta_3 > 0$, `[3,0,0]` for $k > \mu$) IS self-repulsive anti-gravity ($G_{AA} < 0$), while IR `[2,0,1]` ($k < \mu$) IS attractive negative gravitational binding energy ($G_{AA} > 0$)." Also: "$H_2^{\mathrm{Schur}}(P) = \frac12 S_P P^2 \equiv -(G_{AA}/\widetilde G)\frac{P^2}{8r}$ and $\lambda_s = 0$ exact minors".
- gloss: H_2 is the quadratic Hamiltonian of the flat-space perturbations (chi, conjugate momentum p, and P =
  -2D with D a density-like variable). Minimising over (chi,p) leaves (1/2) S_P P^2, and the Schur coefficient
  S_P is exactly -G_AA/(4k^2) (r = k^2/a^2). Inertia triples [n_+, n_-, n_0] of H_2: [3,0,0] (positive
  definite) for k > mu, [2,0,1] for k < mu. The claim: the wavenumber where G_AA changes sign coincides exactly
  with the stability boundary mu, so "stable UV" = "repulsive self-gravity".
- evidence: SymPy, plus interval box certifier (R08) certifying UV [3,0,0] / IR [2,0,1] boxes.
- assessment: plausible new structural observation (a clean Schur-complement link between Hamiltonian
  positivity and the sign of effective gravity). The phrase "[2,0,1] IS attractive negative binding energy"
  is interpretive.
- check: not checked beyond R01 limits.
- where written: folded into `symbolic_theorems()` of probe 1 (cp 1).
- understood: partly.

### R03  AeST at lambda_s = 0: zero-sound-speed Yukawa cutoff   (tier B)
- first / last: 1 / 1
- verbatim: "At $\lambda_s = 0$, $\mu^2 \to +\infty$ and $G_{AA}/\widetilde G = M_0^2/(M_0^2 + k^2/a^2)$ ($M_0^2 = \mathcal{K}'' Q^2/2$) gives a zero-sound-speed spatial Yukawa cutoff (evading Wave-10's local sound-speed no-go `C-25`) with uniform inertia `[2,0,1]` for all finite $k > 0$." Box D: "`[9/10,11/10]x[-1/10,1/10]x[1,4]` uniformly `[2,0,1]` in `907` boxes".
- gloss: with lambda_s = 0 the AeST self-gravity is purely attractive and Yukawa-suppressed above M0, never
  repulsive; the Hamiltonian always has one zero mode.
- evidence: symbolic + certified interval boxes.
- assessment: routine consequence of R01.
- check: limit verified numerically (see R01).
- where: probe 1 / probe 3.
- understood: yes.

### R04  Baryon + AeST two-component growth and static-dynamical duality   (tier B)
- first / last: 1 / 1
- verbatim: "With minimally coupled baryons, $\mathbf{G}_{\mathrm{eff}} = \begin{pmatrix} 1 & 1 \\ 1 & G_{AA} \end{pmatrix}$ satisfies exact static–dynamical duality $\Phi_{\mathrm{static}}/\Phi_{\mathrm{Newton}} \equiv 1 - 1/G_{AA}$, predicts baryon-driven growth ($p_+ \in (0.45, 0.61)$) and dark-to-baryon segregation ($\delta_A/\delta_b < 1$), verified to `0.003%–0.23%` against full 6-state relativistic ODEs."
- gloss: 2x2 effective-gravity matrix coupling baryons (b) and the AeST component (A); p_+ is the growing-mode
  exponent; delta_A/delta_b the density-contrast ratio.
- evidence: comparison with 6-state ODE integration.
- assessment: new computation; the "duality" formula is stated without derivation; 1 - 1/G_AA is (det G_eff)/G_AA,
  i.e. the Schur complement of the AA entry, which is plausible for a static solve but I cannot confirm the
  normalisation.
- check: not checked.
- where: probe 1.
- understood: partly.

### R05  Slow-manifold (Fenichel) Chebyshev maps for AeST response   (tier B)
- first / last: 1 / 1
- verbatim: "Recursive Chebyshev Fenichel maps $H_0..H_3$ solving $\mathcal{R}[H] := C + FH - \dot H - H(A+BH) = 0$ ... pass `aest-response-gate/slow-mode`'s 1% gate across ALL $k/Q_0 = 6..24$ (`0.55%–0.59%` already at $H_0$ ... exposing `0.37%` hidden off-manifold leakage in `probe.py`'s baseline; `0.000083%–0.00126%` at $H_3$ vs invariant IC, vs `24.6%–27.4%` ZP and `117.6%–185.4%` adiabatic)."
- gloss: H is the graph of the invariant slow manifold of a block linear ODE (blocks A,B,C,F); the Riccati-type
  invariance equation R[H]=0 is solved order by order. Errors relative to full integration drop from ~0.6% (H_0)
  to ~1e-5 (H_3), versus 25% for a zero-pressure (ZP) and >100% for an adiabatic approximation.
- evidence: numerical integration (DOP853), stated as audited.
- assessment: routine method (geometric singular perturbation), concrete numbers new.
- check: not checked.
- where: probe 1.
- understood: yes.

### R06  Holding out galaxy anchors collapses the fitted MOND-like threshold   (tier A, measurement / negative)
- first / last: 1 / 1
- verbatim: "Holding out the 6 galaxy anchors (`SPARC_HSB` + `KiDS_WL`) from `gravity`'s 126-system catalog collapses the fitted threshold from `~190 km/s` to `73.9 km/s` (Hill) / `131.0 km/s` (Jeans 2p) (`60.15 km/s` under native ODR ...), exploding holdout $\chi^2$ to `130.24`/`444.16` vs `0.34` (MOND); smooth threshold-free sigmoid beats Hill on held-out `Kettula2015_WL` (`127.28` vs `129.25`) & `Milgrom2019_opt` (`61.01` vs `62.71`), and 5,000-trial `T4` global permutation flags strong cross-catalog offsets ($p = 0.0002$)."
- gloss: a velocity-threshold model of the repository (fitted on 126 systems) depends on six galaxy anchors;
  without them the threshold drops from ~190 to 60-131 km/s and predictive chi-square on held-out data is far
  worse than standard MOND. Cross-catalog systematic offsets are significant (permutation p = 2e-4).
- evidence: numeric fits, independent re-check by the verifier agent (ODR gave 60.15 km/s).
- assessment: concrete negative result (fragility of the repository's threshold claim); credible as stated.
- check: not checked (data not in pack).
- where: probe 2 (implied), cp 1.
- understood: yes.

### R07  Derivative-free Box-Cox chirp estimator   (tier B)
- first / last: 1 / 1
- verbatim: "$\hat\alpha = \arg\min_\alpha (1 - R^2(t, u_\alpha(f(t))))$ + median Welch PSD + bounds-safe parity-lag fixes all 3 bugs of `pair_20_block_00.py`, recovering $\alpha = 3.62 / 3.68$ across $2.5\times$ frequency rescaling ... `-0.01` linear, `1.00` exponential, and `0` FPs on glitch, red noise, parabolic FM, and IAAFT. Scope note from `AUDIT-012`: up-chirp detector (`corr_tf >= 0.85`), high-SNR regime (`noise <= 0.08` 5/5)."
- gloss: estimate a chirp's power-law index alpha by choosing the Box-Cox transform u_alpha of the
  instantaneous frequency f(t) that is most linear in time. A power-law chirp with index ~3.6 is recovered,
  scale-invariant; linear and exponential chirps give the expected limits (-0.01 ~ 0 and 1.00).
- evidence: synthetic tests, AUDIT-012 VERIFIED N1 (high-SNR scope only).
- assessment: routine signal-processing method; whether alpha ~ 3.6 relates to an inspiral law (GW chirp
  f ~ (t_c - t)^{-3/8}) is not stated.
- check: not checked. understood: partly (source signal unknown).
- where: probe 2 (cp 1).

### R08  Exact rational interval box certifier for matrix inertia   (tier B, method)
- first / last: 1 / 1
- verbatim: "Pure stdlib `Fraction` + `math.isqrt` Bunch–Kaufman congruence + power-of-2 diagonal balancing + Gershgorin/Levy–Desplanques BFS box certifier. Certifies real piecewise [rigidity-repo issue] (isolates $L_1+L_2=2$ ...), 3D AeST $H_2$ UV `[3,0,0]` / IR `[2,0,1]` / $\lambda_s=0$ `[2,0,1]` / phase-crossing boxes, and all 13 `point-charges` $C_3/C_4$ 3D electrostatic Morse-index boxes with zero floats." Heron: "$y^2=(L_1+L_2+2)(L_1+L_2-2)(2+L_1-L_2)(2-L_1+L_2)/16$".
- gloss: certifies the inertia (numbers of positive/negative/zero eigenvalues) of a parameter-dependent symmetric
  matrix over whole parameter boxes, by exact congruence and diagonal-dominance bounds. The Heron product gives
  the squared height y of a triangle with sides L1, L2 and base 2 (singular line L1+L2 = 2).
- evidence: run in code; AUDIT-013 PARTIAL/FRAGILE then patched.
- assessment: routine method, careful implementation. Heron formula correct (16 A^2 = product, A = y for base 2).
- check: Heron identity checked by hand: correct.
- where: probe 3.
- understood: yes.

### R09  Witness/Zeno model: N^3 centre-of-mass scaling, k^4 tidal decoherence, exact Lindblad Schur complement   (tier A)
- first / last: 1 (plan) / 4 (verified, ported)
- verbatim: "collective coupling $L_k = e^{ikR}\sum_j e^{ik\xi_j}$ gives exact $W_{\mathrm{CM}}(N) = N^3 W_{\mathrm{single}}$ ($\Gamma_{\mathrm{CM}} = N^2 \Gamma_1, t_{\mathrm{wave}}^{\mathrm{CM}} = N t_{\mathrm{wave}}^{(1)}$), exact cancellation of $O(k^0), O(k^2)$ on internal modes leaving $O(k^4)$ quadrupole tidal rate $\Gamma_{\mathrm{int}} = \frac{\gamma_0 k^4}{8}(\Delta I_{\mathrm{int}})^2$"; "$\mathcal{L}_{\mathrm{eff}}^{\mathrm{inv}} = \mathcal{L}_{\mathrm{inv,inv}} - \mathcal{L}_{\mathrm{inv,wit}}\mathcal{L}_{\mathrm{wit,wit}}^{-1}\mathcal{L}_{\mathrm{wit,inv}}$ with exact rational diagonal decay rate $-\Gamma_{\mathrm{eff}}^{\mathrm{int}} = -(2\gamma_{\mathrm{tid}} + 2g^2/(N^2\gamma_1))$"; "discriminant $\Delta = 4(\gamma_{\mathrm{CM}}^2 - 4g^2)$ ... exact Jordan block / non-diagonalizable EP at $\gamma_{\mathrm{CM}} = 2g$ ... slow eigenvalue $-\lambda_{\mathrm{slow}} = \gamma_{\mathrm{CM}} - \sqrt{\gamma_{\mathrm{CM}}^2 - 4g^2}$ approaches $2g^2/\gamma_{\mathrm{CM}} = 2g^2/(N^2\gamma_1) \to 0$". Cp 4: "exact `N^3` CM vs `O(k^4)` quadrupole tidal multipole law, Huygens–Steiner split, `16x16` pure-$\mathbb{Q}/\mathbb{Q}[i]$ GKSL Tomita–Takesaki / Zeno Schur / EP2 Jordan / Riccati bridge" (AUDIT-018 VERIFIED N2).
- gloss: N particles with zero-mean relative positions xi_j scatter environmental quanta of wavenumber k; the
  centre of mass (CM) decoheres N^2 times faster (rate) and internal structure only feels the quadrupole
  (moment-of-inertia difference Delta I_int) at order k^4, vanishing on configurations with Delta I_int = 0.
  Two-qubit toy (CM qubit x relative qubit): Hamiltonian H_mix = g X(x)Z, dephasing gamma_CM D[Z(x)I] with
  gamma_CM = N^2 gamma_1, tidal dephasing gamma_tid D[Z(x)Z]. Eliminating the CM coherences gives an effective
  relative-coherence decay 2 gamma_tid + 2g^2/gamma_CM (quantum Zeno suppression as N grows).
- evidence: exact Fraction code, AUDIT-018 VERIFIED N2.
- assessment: N^2 collective-decoherence scaling and multipole cancellation are textbook (Joos-Zeh-type
  scattering decoherence); the Lindblad Schur complement is a routine adiabatic elimination done exactly. The
  "exact rate" is exact for the static (zero-frequency) Schur complement, not for the true slow eigenvalue.
- check: built the 16x16 superoperator numerically. g=1, gamma_CM=5, gamma_tid=0: exact slow rate 0.417424 =
  5 - sqrt(21) as claimed; Schur value 2g^2/gamma_CM = 0.4 is the leading-order approximation (claim "approaches"
  is correct). gamma_CM=2g gives a degenerate pair (EP) as claimed. With gamma_tid=0.3 the Schur value 1.0 versus
  an exact eigenvalue 1.0468: the Schur formula is approximate there, not an exact decay rate of the dynamics.
- where: `probes/gravity/probe4_witness_zeno_schur.py`; ported to a `quantum.gksl_lindblad_zeno` module (cp 4).
- understood: yes.

### R10  Fuzzy-dark-matter "crowd" bridge (planned Part C)   (tier B, unfinished)
- first / last: 1 / 1
- verbatim: "Compute the exact $N^3$ CM-witness amplification and $1/N^2$ Zeno protection scaling for `witness-map/model.js`'s `CROWDS` (`sun`: $m=10^{-22}\text{ eV}$, $N \sim 10^{93}$; `sun-heavy`: $3\times 10^{-19}\text{ eV}$; `core` Eridanus II soliton: $8\times 10^{-23}\text{ eV}$, directly linked to `gravity` `C-03`'s $M r_{1/2} = 3.925 \hbar^2/(G m^2)$) under gravitational black-hole horizon witnessing (`model.js` line 105: $\Gamma_{\mathrm{BH}} \propto m^2 \Delta x^4$)."
- gloss: apply R09 scalings to ultralight-boson dark-matter halos; M r_{1/2} = 3.925 hbar^2/(G m^2) is the
  standard ground-state soliton mass-radius relation (r_{1/2} half-mass radius, m boson mass).
- evidence: none (plan). Port in cp 4 covers "Parts A & B" only.
- assessment: soliton relation is known (literature value 3.925); the bridge is speculative and no result appears.
- check: not checked. understood: partly. where: nowhere stated as completed.

### R11  Hawking-bridge probe: Werner GKSL constant and su(2) modular freezing   (tier B)
- first / last: 3 / 4
- verbatim: "symbolic SymPy-proved Werner $\mathcal{C}_{\mathrm{GKSL}} \equiv \frac{32}{3}\mathcal{O}_{\mathrm{clock}}$ constant over all $O(2)$ and reciprocal $\mathfrak{su}(2)$ Schur freezing $S_{\mathrm{mod}}|_{\mathfrak{su}(2)} = \lambda(q)^{-1} \to 0$"; also "tripartite singular-horizon Haynsworth–Schur + Krein null-coupling inertia, `N=6` pure-$\mathbb{Q}$ Page turnaround `R_opt`/`R_H4`".
- gloss: on a Werner state family, a Lindblad-based quantity C_GKSL is a fixed multiple 32/3 of a "clock"
  observable for every O(2) basis rotation; a modular-operator Schur block shrinks to zero.
- evidence: SymPy; AUDIT-041 VERIFIED, "honest N1".
- assessment: not enough definitions to judge; labelled N1 (synthesis) by the source itself. Hawking/Page
  connection is analogy.
- check: not checked. understood: no (definitions of C_GKSL, O_clock, lambda(q) absent).
- where: `EXP/symbiosis/round3/hawking-bridge/horizon_schur_modular/`.

### R12  Boundary double-Schur holonomy invariant (graph "holographic Hodge-1" theorem)   (tier A)
- first / last: 3 / 4 ("Confirmed N2 4-part finite-graph unifying theorem")
- verbatim: "equip $G$ with the exact unit-modulus rational Cayley $U(1)$ connection $u_e(t) = \frac{1 + i t c_e}{1 - i t c_e}$ and expand the boundary Dirichlet-to-Neumann Schur complement $\Lambda_\partial(t) = L_{\partial\partial}(t) - L_{\partial I}(t) L_{II}(t)^{-1} L_{I\partial}(t) = \Lambda_0 + i t \Lambda_1 + t^2 \Lambda_2 + O(t^3)$ ... $$\mathcal{H}_\partial(c) := \frac{1}{4}\Bigl(\mathbf{1}_\partial^\top \Lambda_2 \mathbf{1}_\partial - (\Lambda_1 \mathbf{1}_\partial)^\top \Lambda_0^+ (\Lambda_1 \mathbf{1}_\partial)\Bigr).$$ ... $\mathcal{H}_\partial(c) \equiv \|\Pi_{\ker(d_0^\top W)} c\|_W^2 = \|c\|_W^2 \kappa_{H^1}(c)$ identically for ALL $\partial \neq \emptyset$" (prototype values "`3964/249`", "$K_5$ `5369296/202113`", "trees `0`").
- gloss: G a finite connected graph with positive rational edge weights w (W = diag w), boundary vertex set
  "partial", interior I, c an edge 1-cochain. Twisting the graph Laplacian by the Cayley phases u_e(t) and taking
  the Dirichlet-to-Neumann map Lambda (Schur complement onto the boundary), the second-order combination H
  equals the W-norm squared of the harmonic (cycle-space) part of c, independent of which and how many boundary
  vertices are used, down to one vertex. Pure gradients (c = d0 alpha) and trees give 0.
- evidence: exact prototypes; AUDIT-047 confirmed "N2", "0 counterexamples".
- assessment: plausible and correct (my check); conceptually it is the small-angle expansion of the known
  magnetic-Laplacian/Kirchhoff energy (the phase angle is ~2tc_e, energy ~ 4t^2 ||Pi c||^2, hence the 1/4), so
  "new" mainly in packaging; boundary independence is the nice part.
- check: random 7-vertex, 10-edge weighted graph, numerical t-expansion by finite differences: ||Pi c||_W^2 =
  15.30743; H for boundaries {0},{3},{0,2},{1,5,6},{0..5} = 15.3072-15.3078 (agreement to finite-difference
  error ~1e-5). Part 1 confirmed.
- where: `EXP/symbiosis/round4/hawking-theorem/boundary_double_schur_hodge_theorem.py`, later a `hawking`
  package (cp 3).
- understood: yes (part 1).

### R13  Parallel-sum horizon-screening inequality and non-commuting limits   (tier B)
- first / last: 3 / 3
- verbatim: "$$\mathbf{1}_\partial^\top \Lambda_\partial(t, \varepsilon) \mathbf{1}_\partial \le \frac{C_{\mathrm{cut}}(\varepsilon)\,\mathcal{E}_{\mathrm{hol}}(t)}{C_{\mathrm{cut}}(\varepsilon) + \mathcal{E}_{\mathrm{hol}}(t)} \le \min\bigl(C_{\mathrm{cut}}(\varepsilon),\ \mathcal{E}_{\mathrm{hol}}(t)\bigr),$$ with **exact equality** on vertex-transitive rings $C_L$ ... Forces non-commuting limits ($\lim_{\varepsilon\to 0^+}\lim_{t\to 0} = \|\Pi_{H^1(H)} c\|_W^2 > 0$ vs $\lim_{t\to 0}\lim_{\varepsilon\to 0^+} = 0$)".
- gloss: if the twisted region H ("horizon") is attached through a weak cut of conductance C_cut, the boundary
  energy is at most the series (parallel-sum) combination of the cut conductance and the holonomy energy E_hol.
- evidence: variational argument (restricting the Dirichlet minimum to a two-value trial function), prototypes.
- assessment: routine (Rayleigh/Thomson variational bound; series conductance). The limit statement as quoted
  appears to need the normalisation of R12 (divide by t^2); otherwise both orders give 0. Flag.
- check: not checked. understood: partly. where: same file as R12.

### R14  Signed 2-lift Dirichlet-to-Neumann splitting   (tier B)
- first / last: 3 / 3
- verbatim: "$M_{\mathrm{deck}}^\top \tilde{\Lambda}_{\tilde\partial} M_{\mathrm{deck}} \equiv 2(\Lambda_\partial^{(+1)} \oplus \Lambda_\partial^{(\sigma)})$ over $\mathbb{Q}$, with $\operatorname{rank}(\Lambda_\partial^{(\sigma)}) = |\partial| \iff \det(\Lambda_\partial^{(\sigma)}) > 0 \iff [\sigma] \neq 0 \in H^1(G, \mathbb{Z}_2)$."
- gloss: a Z2 signing sigma defines a double cover; its DtN map block-diagonalises into the ordinary and the
  signed DtN maps; the signed one is nonsingular exactly when the signing is not a coboundary.
- assessment: known (Bilu-Linial lift spectrum splitting; signed Laplacian singular iff balanced). Routine.
- check: not checked. understood: yes. where: same as R12.

### R15  Multi-slit looped-Schur Sorkin order law; quartic nonlinearity kills I_5   (tier B)
- first / last: 4 / 5 (verifier: N1)
- verbatim: "every order-$g^d$ term in $|\mathcal{A}_S(g)|^2$ touches $\le d + 2$ slits, so inclusion-exclusion proves **$[g^k] I_M^{\mathrm{loop}}(g) \equiv 0$ for all $0 \le k < M - 2$ and $I_M^{\mathrm{loop}}(g) = O(g^{M-2})$** (verified exact formal series: `M=2: 1/15`, `M=3: 26/225`, `M=4: -5623/245700`, `M=5: 59629/463320`...)"; "quartic Kerr nonlinearity $P_S = |\Psi_S|^2 + \eta |\Psi_S|^4$ has $I_3 \neq 0, I_4 \neq 0$ ... YET **$I_5^{\mathrm{quartic}} \equiv 0$ IDENTICALLY**"; "$\mathcal{V}_M^2 + \mathcal{D}_M^2 \equiv 1$ & Schmidt purity duality $\operatorname{Tr}(\rho_S^2) \equiv \operatorname{Tr}(\rho_C^2)$".
- gloss: Sorkin's M-th order interference term I_M vanishes for Born-rule optics; with slit-slit multiple
  scattering of strength g it first appears at order g^{M-2}. A |psi|^4 detection law has terms touching at most
  4 slits, so I_5 = 0. Visibility/distinguishability complementarity and equal Schmidt purities for pure states.
- assessment: routine consequences of inclusion-exclusion (degree counting); complementarity and Schmidt
  duality are textbook. Verifier's N1 grading is fair.
- check: degree-counting argument checked by reasoning: correct. understood: yes.
- where: `quantum_unified_obstruction.py` / `quantum` package v0.1.0.

### R16  Complex-phase surgical edge severing and two-phase Green's-function tomography   (tier A)
- first / last: 4 / 5 ("N2 CONFIRMED on Theorem Q2")
- verbatim: "$$\Lambda_B^{(G)}(u_{e^*}) - \frac{(\Lambda_B(u_{e^*})\mathbf{1}_B)(\Lambda_B(u_{e^*})\mathbf{1}_B)^\dagger}{\Phi_B(u_{e^*})} \;\equiv\; \Lambda_B^{(G \setminus \{e^*\})}(1)$$ (100% independent of phase angle $u_{e^*} \neq 1$ ...)"; "$$\frac{1}{\Phi_B(u_{e^*})} \;\equiv\; \frac{1}{w_{e^*} c_{\mathrm{harm}}^{(B)}(e^*) |1 - u_{e^*}|^2} \;+\; G_{\mathrm{cut}}^{(B)}(u, v), \qquad G_{\mathrm{cut}}^{(B)}(u, v) := \bigl(L_{II}^{(G\setminus\{e^*\})}\bigr)^{-1}_{uv} \ge 0.$$"; "$$G_{\mathrm{cut}}^{(B)}(u, v) = \frac{2}{\Phi_B(-1)} - \frac{1}{\Phi_B(i)}, \qquad \frac{1}{w_{e^*} c_{\mathrm{harm}}^{(B)}(e^*)} = \frac{4}{\Phi_B(i)} - \frac{4}{\Phi_B(-1)}.$$" Example: "$G_{\mathrm{cut}}(0,1) = 3/7$ and $w_{01} c_{\mathrm{harm}}^{(B)} = 274/249$"; Z4 cover: "$(F_4 \otimes I_B)^\dagger \tilde\Lambda_{\tilde B}(F_4 \otimes I_B) \equiv 4 \bigoplus_{r=0}^3 \Lambda_B^{(\chi^r)}$ (sector monopoles `0, 12/5, 24/5, 12/5`)".
- gloss: put an arbitrary unit phase u on one edge e* = (u,v). A rank-one correction of the boundary DtN map
  (Phi_B = 1^T Lambda_B 1, the "monopole") removes the edge entirely, whatever the phase. The reciprocal monopole
  is a series sum of a phase-dependent edge term and a phase-independent interior Green's function of the
  severed graph; measuring Phi_B at u = i and u = -1 recovers both.
- evidence: exact prototypes; AUDIT-056 N2.
- assessment: plausible new identity of Sherman-Morrison type; the two-phase inversion is elementary given the
  law.
- check: algebra: with a = w c_harm, |1-i|^2 = 2, |1-(-1)|^2 = 4, so 1/Phi(i) = 1/(2a)+G, 1/Phi(-1) = 1/(4a)+G;
  2/Phi(-1) - 1/Phi(i) = G and 4/Phi(i) - 4/Phi(-1) = 1/a. Correct. The main severing law was not re-derived.
- where: `quantum_unified_obstruction.py`, `quantum` v0.1.0 (published as a draft pull request, cp 5).
- understood: partly (definition of c_harm not given).

### R17  Werner-family eraser / CHSH / modular freezing unification   (tier C)
- first / last: 4 / 5
- verbatim: "$\rho_{SC}(V) = V|\Phi^+\rangle\langle\Phi^+| + \frac{1-V}{4} I_4$ ... delayed-choice eraser $V_X = D_Z = V$, 3-4-5 CHSH $S = \frac{14}{5} V > 2$ ($V > 5/7$), reciprocal $\mathfrak{su}(2)$ modular-Schur freezing $S_{\mathrm{mod}}(V)|_{\mathfrak{su}(2)} = \frac{(1-V)(1+3V)}{(1+V)^2} I_3 \to 0$".
- gloss: Werner state with visibility V; CHSH value with rational (3-4-5 triangle) measurement angles is
  (14/5)V, just below Tsirelson's 2 sqrt 2 V.
- assessment: textbook (rational-angle CHSH); verifier graded N1.
- check: 14/5 V > 2 iff V > 5/7, correct; 14/5 = 2.8 < 2.828. understood: partly (modular formula not derived).
- where: same package.

### R18  Graph shunt monotonicity and decoherence parallel-sum drop   (tier C)
- first / last: 4 / 4
- verbatim: "adding an untwisted shunt on asymmetric `c=[1,0,0]` *stiffens* `E_bnd` monotonically toward parallel-sum ceiling `12/35`, while decohering coherent link weight `w_coh = 1/(1+gamma_obs)` drives an exact parallel-sum drop (`12/25 -> 1/10 -> 0`)."
- assessment: routine (Rayleigh monotonicity). check: not checked. understood: partly.

### R19  Exact-Q 4D GR engine and ADM constraint identities (warp-drive track S28)   (tier B)
- first / last: 18 / 19
- verbatim: "$ds^2 = -N^2 dt^2 + \delta_{ij}(dx^i + \beta^i dt)(dx^j + \beta^j dt)$"; "Arbitrary-lapse Hamiltonian constraint ($16\pi N^2 \rho_E \equiv \nabla\cdot\mathbf{J}_{\mathrm{ADM}} - \frac{1}{2}|\boldsymbol{\omega}|^2$) and momentum constraint ($16\pi j_i \equiv -\frac{1}{N}(\nabla\times\boldsymbol{\omega})_i - \frac{2}{N^2}(\partial_j N)(S_{ij} - \delta_{ij}\operatorname{tr}S)$) with `0` residual"; "$16\pi j_i = -2 G_{\hat{0}\hat{i}}$ ... (**note the minus sign** ...)".
- gloss: Christoffel -> Riemann -> Einstein tensors over exact rationals on polynomial metric jets with lapse N,
  shift beta, flat 3-metric (later conformal factor psi^4). Eulerian energy density rho_E and momentum density
  j are expressed through a divergence of an ADM current J_ADM, the shift vorticity omega = curl beta and the
  shift strain S_ij. The source does not define J_ADM; for unit lapse and flat slices the known identity is
  16 pi rho = (K^2 - K_ij K^ij), expressible as a divergence minus |omega|^2/2.
- evidence: zero residual on generic jets; AUDIT-128R2 VERIFIED.
- assessment: known identities (flat-slice ADM; cf. Natário/Lobo-Visser "warp drives need negative energy" for
  unit lapse), carefully re-derived with explicit sign conventions. Useful infrastructure.
- check: not checked. understood: partly (J_ADM undefined in pack).
- where: `EXP/track-s28-alcubierre-adm-slemma-tomography/alcubierre_adm_oracle.py`.

### R20  Gullstrand-Painlevé Schwarzschild control and Gauss-law flux   (tier C)
- first / last: 18 / 18
- verbatim: "($M=2, r\in\{1,4,9,16\} \implies \sqrt{2M/r}\in\mathbb{Q}$): vacuum $G_{\mu\nu}\equiv 0$, $\rho_E \equiv 0$, $\boldsymbol{\omega}\equiv 0$, radius-independent flux $\oint \mathbf{J}_{\mathrm{ADM}}\cdot d\mathbf{S} \equiv 16\pi M$."
- gloss: in Painlevé-Gullstrand coordinates Schwarzschild is a unit-lapse flat-slice "shift" metric; choosing
  r so that sqrt(2M/r) is rational keeps everything exact. The surface integral of J_ADM measures 16 pi M.
- assessment: known (ADM mass from flat-slice shift), good negative control.
- check: sqrt(4/r) for r = 1,4,9,16 gives 2,1,2/3,1/2: rational. understood: yes.

### R21  Unit-lapse total energy is negative for compact warp bubbles   (tier B)
- first / last: 18 / 18
- verbatim: "Unit-lapse sign-flip duality: pointwise $-G^0{}_0 \equiv 8\pi(\rho_E - \boldsymbol{\beta}\cdot\mathbf{j}_E)$ and exact 3D polynomial integration over compactly supported bubble on $[-1, 1]^3$ proving $\int(-2G^0{}_0) = -\int(16\pi\rho_E) = +\frac{1}{2}\|\boldsymbol{\omega}\|^2 > 0$."
- gloss: for unit lapse, the divergence term integrates to zero on compact support, so total Eulerian energy is
  -(1/32 pi) times the squared L2 norm of the shift vorticity: negative unless the shift is irrotational.
- assessment: known result (unit-lapse warp drives violate WEC in the integral; cf. Natário 2002, Lobo-Visser),
  verified exactly on a polynomial bubble.
- check: not checked. understood: yes.

### R22  Hawking-Ellis type IV from a non-unit lapse; Eulerian blind spot   (tier A)
- first / last: 18 / 18
- verbatim: "Irrotational non-unit-lapse Type-IV trigger ($\boldsymbol{\omega}=0, N=3/2, \partial_x N=5, S=I_3 \implies G_{\hat{0}\hat{0}}=4/3>0, G_{\hat{0}\hat{1}}=-40/9, G_{\hat{1}\hat{1}}=-4/3, \Delta_{(0,1)}=-6400/81<0$, null NEC violation witness, plus unit-lapse control $G_{\hat{0}\hat{i}}=0$)"; "Eulerian blind-spot witness ($N=1, \boldsymbol{\omega}=0, S=I_3, \partial_t S_{22} = \partial_t S_{33} = -3$): $G_{\hat{0}\hat{0}}=+3>0, G_{\hat{0}\hat{i}}=0, G_{\hat{1}\hat{1}}=-9 \implies G_{\hat{0}\hat{0}}+G_{\hat{1}\hat{1}}=-6<0$ (violated by null $(1,1,0,0)$, Pythagorean quadruple $(7,6,3,2)$, and timelike $(5,4,0,0)$)."
- gloss: hatted indices are orthonormal-frame components. A lapse gradient with an irrotational shift already
  produces energy flux G_01 large enough that the (t,x) block of the stress tensor has complex eigenvalues
  (Hawking-Ellis type IV, which violates NEC). Second example: positive Eulerian energy density (+3) yet NEC and
  WEC violated for boosted/null observers ("blind spot" of Eulerian-only energy checks).
- evidence: exact-Q engine.
- assessment: concrete new computation; the qualitative point (Eulerian rho_E >= 0 is insufficient) is known in
  warp-drive literature, the type IV-from-lapse example is a neat exact witness.
- check: discriminant (G00+G11)^2 - 4 G01^2 = 0 - 4(1600/81) = -6400/81: correct. Null vector 1-1+0+0=0;
  7^2 = 6^2+3^2+2^2 (null); 5^2-4^2 = 9 > 0 (timelike). G00+G11 = -6 and 25*3 + 16*(-9) = -69 < 0: correct.
- where: track S28 oracle.
- understood: yes.

### R23  Alcubierre metric: w = +3 equation of state and mandatory type IV shoulders   (tier A)
- first / last: 18 / 18
- verbatim: "Off-equatorial full-4D check: $G_{\hat{0}\hat{0}} = -\frac{1}{4}v^2|\nabla_\perp f|^2$, $G_{\hat{1}\hat{1}} \equiv 3 G_{\hat{0}\hat{0}}$."; "Smooth $C^3$ septic Hermite profile $h(u) = 1 - 35u^4 + 84u^5 - 70u^6 + 20u^7$ on $\rho \in [4, 6]$ ($R=4, \Delta=2, v=2$): inner shoulder $u=1/10$ (Type IV), core inflection $u=1/2$ (Type I, still NEC/WEC violated), outer shoulder $u=9/10$ (Type IV), plus exact velocity sweep $v \in \{2, 1, 1/2, 1/5, 1/10\}$ proving Type-IV fraction increases strictly as $v \to 0^+$."
- gloss: Alcubierre bubble with shape function f, speed v; Eulerian energy density is the known -(v^2/32 pi)
  |grad_perp f|^2 (times 8 pi). The claim G_11 = 3 G_00 (longitudinal pressure = 3 x energy density, "w = +3")
  is stated for the full 4D off-equator case. With a C^3 smooth profile, the shoulders of the wall are type IV;
  the type-IV fraction grows as v -> 0.
- evidence: exact-Q engine; AUDIT-128R2 VERIFIED.
- assessment: G_00 formula known. "G_11 = 3 G_00 identically" I cannot confirm from memory (the Alcubierre stress
  tensor is not that simple in general; it may hold for the Eulerian xx component at the sampled points). Type IV
  regions in Alcubierre walls are discussed in recent literature; the velocity trend is a plausible new
  observation. Treat "w = +3" as unverified.
- check: septic Hermite profile: h(0)=1, h(1)=0 and derivatives 1-3 vanish at both ends (C^3 smoothstep);
  h(1/2) = 1/2. Correct.
- where: track S28 oracle.
- understood: partly.

### R24  Exact S-lemma / Krein-inertia engine for observer-robust energy conditions   (tier B, method)
- first / last: 18 / 18
- verbatim: "Observer-robust NEC/WEC/SEC/DEC satisfaction via exact rational multipliers $(\lambda_{\mathrm{NEC}}, \lambda_{\mathrm{WEC}}, \lambda_{\mathrm{SEC}}, \mu_{\mathrm{DEC}})$ + `n_- == 0` (tested on non-diagonal Pythagorean-boosted $v=3/5$ perfect fluid). Exact violation witnesses via Pythagorean quadruples ($(3,2,2,1)$ on Alcubierre core ...)".
- gloss: an energy condition "T(u,u) >= 0 for all timelike u" is a quadratic-form statement on a cone; the
  S-lemma reduces it to positive semidefiniteness of T - lambda*eta for some multiplier lambda, certified by
  exact LDL^T inertia (no negative eigenvalue). Violations are exhibited with integer null/timelike vectors.
- assessment: routine and correct technique (S-lemma for Lorentz cone), nicely made exact.
- check: (3,2,2,1): 9 = 4+4+1, null. understood: yes. where: track S28.

### R25  Natário zero-expansion Stokes minimum and finite-aspect Stokes energies   (tier B)
- first / last: 18 / 18
- verbatim: "Exact polynomial verification of $f^*(x) = \frac{3}{2}x^2 - x^3$ giving thin-wall constant `1/4` vs quintic $C^2$ competitor `5/14 > 1/4` (with Euler–Lagrange cross-term `= 0` and exact SOS gap)"; "`|E_Stokes| / (v^2 R)`: $\Delta/R=1/10 \to 2014683/6616$, $1/5 \to 41859/908$, $1/2 \to 1899/376$, $1 \to 93/68$ (and $\Delta/R=1/100 \to E\cdot\varepsilon^3 = 0.255044 \to 1/4$)".
- gloss: for the Natário (divergence-free) warp drive the negative energy is a Stokes-flow dissipation; among
  wall profiles the cubic f* minimises a thin-wall energy coefficient (1/4), beating a quintic C^2 profile
  (5/14). Energies for concentric spheres at finite wall-to-radius ratio Delta/R scale like (Delta/R)^{-3} with
  coefficient -> 1/4.
- evidence: exact polynomial integration; cites an external preprint.
- assessment: plausible; the functional being minimised is not given, so the 1/4 cannot be reproduced here
  (simple candidates int f''^2 = 3, int f'^2 = 3/10 do not give 1/4). eps^3 scaling consistent with numbers
  (Delta/R = 1/10 gives 304.5 ~ 0.3 x 1000).
- check: not checked. understood: partly.

### R26  Beltrami shift mode   (tier C)
- first / last: 18 / 18
- verbatim: "($\mathbf{k}=(3,4,0), \lambda=5$, phase $(3/5, 4/5)$): $\nabla\cdot\boldsymbol{\beta}=0$, $\nabla\times\boldsymbol{\beta}=5\boldsymbol{\beta}$, $16\pi\mathbf{j}_E = -25\boldsymbol{\beta}$, $16\pi\rho_E = -\frac{\lambda}{2}(\boldsymbol{\beta}\cdot\boldsymbol{\omega})$".
- gloss: a force-free (curl beta = lambda beta) shift; |k| = 5 = lambda. Then |omega|^2 = lambda (beta.omega),
  consistent with R21's -|omega|^2/2 term. Note momentum density -25 beta = -lambda^2 beta from curl omega.
- assessment: routine. check: |k| = 5 consistent. understood: yes.

### R27  Superluminal Alcubierre Killing horizons; front/rear white-/black-hole Christoffels   (tier B)
- first / last: 18 / 19
- verbatim: "Superluminal ($v=2$) Killing horizon at exact midpoint $u_H=1/2, r_H=5, f(r_H)=1/2=1-1/v$, exact front/rear surface gravities $\kappa_\pm = \mp v f'(r_H)$, Pfenning–Ford exponent $v^2$, and subluminal ($v=3/5$) absence of horizons ($g'_{tt} \le -16/25 < 0$)"; cp 19: "4D comoving Christoffel $\Gamma^0_{00}$ front white-hole `-35/16` / rear black-hole `+35/16`".
- gloss: in the bubble frame, horizons sit where v f = v - 1 i.e. f = 1 - 1/v; with the septic profile on
  [4,6] and v = 2, f = 1/2 at the midpoint r = 5. Surface gravities of opposite sign at the front (white-hole-like)
  and rear (black-hole-like).
- assessment: known structure (Hiscock; Finazzi-Liberati-Barceló), exact instance. 35/16 = (v/2)... matches
  h'(1/2) = -35/16 (septic Hermite slope at midpoint) times scale factors; plausible.
- check: h(1/2) = 1/2 = 1 - 1/2 (see R23 check); r_H = 4 + 2*(1/2) = 5. Consistent. h'(1/2) = -35/16 per u;
  consistent with the quoted Christoffel magnitude if the factors of v/Delta cancel (not verified).
- understood: yes. where: track S28.

### R28  Lichnerowicz constraint, Van Den Broeck collar, positive-energy boosted shells   (tier A)
- first / last: 18 / 18
- verbatim: "$16\pi\rho_E \equiv -8\psi^{-5}\Delta\psi + K^2 - K_{ij} K^{ij}$"; "Van Den Broeck compact collar zero-integral $\int \psi^5 R^{(3)} = -8\int \Delta\psi \equiv 0$ vs Schwarzschild tail $\psi = 1 + M/(2r) \implies 16\pi M_{\mathrm{ADM}} > 0$"; "Israel thin shell ($s=\sqrt{1-2M/R}=4/5 \implies R/M=50/9 > 9/4 > 25/12$): $8\pi R\sigma = 2/5, 8\pi R p_\theta = 1/40$, passes WEC+NEC+SEC+DEC after boost $v=3/5$; negative control $s=1/6 \implies R/M=72/35 < 25/12$ violates DEC (`p_theta = 25/12 > sigma = 5/3`)"; smooth shell: "$\rho=140800/4084101, p_r=-60800/85766121, p_t=-25462400/1629556299$, Lichnerowicz residual `0`, WEC/NEC/SEC/DEC all `True` (even after Pythagorean boost $v=3/5, \gamma=5/4$)".
- gloss: Hamiltonian constraint for conformally flat slices (psi conformal factor, K_ij extrinsic curvature). A
  compactly supported conformal collar contributes zero total 3-curvature energy; a Schwarzschild tail gives
  positive ADM mass. Static thin shell: Minkowski inside, Schwarzschild (mass M) outside at radius R; surface
  energy density sigma and tangential pressure p_theta from Israel junction conditions. The dominant energy
  condition p_theta <= sigma holds iff R/M >= 25/12. Energy conditions are frame-independent, so passing after a
  boost is a consistency check of the S-lemma engine, not new physics.
- evidence: exact-Q engine, AUDIT-128R2.
- assessment: textbook (Israel shell, Buchdahl 9/4, DEC threshold 25/12 is known); a good exact-rational
  "steelman" that positive-energy subluminal shells exist. The 25/12 threshold is correct (my check).
- check: s = 4/5: R/M = 50/9, 8 pi R sigma = 2(1-s) = 2/5, 8 pi R p = (1-M/R)/s - 1 = 1/40. s = 1/6: R/M = 72/35,
  2(1-s) = 5/3, p-term = 25/12 > 5/3. Solving p = sigma numerically gives R/M = 2.083333 = 25/12. All correct.
- where: track S28. understood: yes (smooth-shell numbers not checked).

### R29  Black-hole shadow critical impact parameter, "DMPR q = -1"   (tier B)
- first / last: 21 / 21
- verbatim: "Pure-$\mathbb{Q}$ algebra refined DMPR `q = -1` exact shadow to $b_{\mathrm{crit}}^2(-1) = (71 + \sqrt{4913})/4 \in (141/4, 71/2) = (35.25, 35.50)$ (`~35.2732 M^2`)."
- gloss: critical (photon-sphere) impact parameter squared for some charged/deformed black-hole metric labelled
  DMPR with parameter q = -1, in units M^2 (Schwarzschild value 27 M^2).
- assessment: new computation of unknown context; number internally consistent. Metric not identified.
- check: 4913 = 17^3, sqrt = 70.0928; (71 + 70.0928)/4 = 35.2732, inside (35.25, 35.5). Correct arithmetic.
- where: nowhere stated. understood: no (metric unknown).

### R30  Top-p truncation extinction and hysteresis band theorem (generative collapse model)   (tier A)
- first / last: 2 / 3 (AUDIT-032 VERIFIED N2)
- verbatim: "prefix $S_K=\{1..K\}$ supports an exact fixed point $P^*_K$ of $F_{p,\alpha}(P)=(1-\alpha)\mathcal{N}_p(P)+\alpha q$ iff: (C1) $Q(K) \ge 1 - \frac{1-p}{\alpha}$ AND (C2) $\frac{1-\alpha(1-Q(K))}{Q(K)} Q(K-1) < p$, with exact closed-form $P^*_K(i) = \frac{1-\alpha(1-Q(K))}{Q(K)} q_i$ ($i\le K$), $\alpha q_i$ ($i>K$)"; "exact hysteresis band is **`[K_min=9, K_max=19]`**, bracketing live ... `distinct_valid = 14.4`"; "(3) Metastable hysteresis ($\alpha_{\mathrm{ext}} < \alpha < \alpha_{\min}=(1-p)/T_0 = 0.4383$ ...)".
- gloss: model of recursive self-training: each generation takes top-p nucleus truncation N_p of the previous
  distribution and mixes in a fraction alpha of the true distribution q (strictly decreasing, cumulative Q).
  Fixed points supported on the first K tokens exist exactly for K in a band; tail-token survival has four
  phases controlled by alpha, p and the tail mass T_0.
- evidence: exact Fraction proofs, Monte Carlo replay, external toy run.
- assessment: plausible new closed-form result for a stylised model; useful.
- check: (1-p)/T_0 with T_0 = 0.011408 gives 4.383 at p = 0.95 but 0.4383 at p = 0.995. The quoted
  alpha_min = 0.4383 therefore belongs to p = 0.995 (the phase-2 example), not to the p = 0.95 setting used for
  the [9,19] band: a parameter mismatch in the summary (at p = 0.95 alpha_min > 1, so phase 4 is impossible).
  alpha T_0 = 0.0011408 and 40*0.001/5000.8 = 8.0e-6 match the quoted floors.
- where: `EXP/symbiosis/dynamics-cross/probe_s4_scry_topp_extinction.py`.
- understood: yes.

### R31  RL score-centering identities and the RIPO factor-of-2   (tier B)
- first / last: 6 / 7
- verbatim: "$\mathbb{E}_q[R\,s_{y_t}] = \mathbb{E}_q[R]\,\bar{s} + \operatorname{Cov}_q(R, s_{y_t})$, where $s_v = \nabla_\theta \log p_v$, $\bar{s} = \sum_v q_v s_v = -\nabla_\theta D_{\mathrm{KL}}(q \| p_\theta)$ (**forward / M-projection KL** ...)"; "$d_{\text{geom}}(\pi_{\text{old}}, \pi_\theta) = \frac{1}{2}\pi_{\text{old}}(r - 1)^2 \le \delta \implies |r - 1| \le \epsilon(\pi_{\text{old}}) = \sqrt{\delta / \pi_{\text{old}}}$ (wait: note the missing factor of $2$ ...)"; "zero drift under arbitrary non-negative weights $w_v$ ... requires subtracting the **$w$-weighted mean score** $\bar{s}_{q,w} = \frac{\sum_v q_v w_v s_v}{\sum_v q_v w_v}$"; "$\sum_v \frac{p_\theta(v)^2}{q(v)} = 1 + \chi^2(p_\theta \| q)$"; cp 7: "$\|e_{\mathrm{SC}}\|_2^2 - \|e_{\mathrm{off}}\|_2^2 = -(\|d\|_2^2 + 2\langle e_{\mathrm{SC}}, d\rangle)$".
- gloss: covariance decomposition of a policy-gradient estimator; centring the score removes the drift term.
  The agent noticed a missing factor 2 in a trust-region bound: (1/2)pi(r-1)^2 <= delta is equivalent to
  |r-1| <= sqrt(2 delta/pi), not sqrt(delta/pi).
- assessment: identities are textbook; the factor-2 observation is correct (the external worked example indeed
  gives d = delta/2); the weighted-centering trap is a routine but useful correction.
- check: factor-2 by hand: correct; worked example 0.5*0.8*0.025 = 0.01 = delta/2: correct.
- where: planned `rl_triad_composition_audit.py` (no result reported later; see Threads that stop).
- understood: yes.

### R32  Conformal prediction finite-sample combinatorics; Wilson bound   (tier B)
- first / last: 11 / 11
- verbatim: "`math.ceil((n + 1) * (1.0 - alpha))` overshoots exact integer rank by `+1` on `(n=149, alpha=18/100)` (`123 -> 124`) and `(n=29, alpha=7/10)` (`9 -> 10`)"; "over ALL $\binom{6}{3} = 20$ splits ... disjoint fixed calibrator achieves **`19/20`** ..., whereas in-sample coupled selector collapses to **`1/2`**"; "LAC empty set is reachable iff $\hat{q} < 1 - 1/k$"; "`12/12` at 95% $z = 16449/10000 \to$ **`[0.816010, 0.816011]`**".
- gloss: floating-point ceil of (n+1)(1-alpha) can be off by one; exact enumeration shows calibration reuse
  destroys coverage; least-ambiguous classifier sets can be empty; Wilson lower bound for 12 successes in 12.
- assessment: routine but correct-looking. check: (n+1)(1-a) = 150*0.82 = 123 exactly, float gives 123.00000000000001
  plausibly -> 124; Wilson 12/(12+z^2) = 0.81601: correct.
- understood: yes. where: track S10 oracle.

### R33  Weight-edit algebra (rank-1 versus sparse edits)   (tier B)
- first / last: 9 / 10
- verbatim: "rank-1 ($\Delta W = uv^\top \implies \|\Delta W\|_F^2 = \|\Delta W\|_2^2 = \|u\|_2^2\|v\|_2^2$)"; "root-free Gram rank-1 defect $\|\Delta\|_F^4 - \|\Delta^\top\Delta\|_F^2$, exact row-pruning closed-form leakage identity $E_R(1-E_R)\|\Delta_0\|_F^2$"; "Claimed `131,072` changed values ... vs. actual **`130,188`** non-zero `bf16` entries (... **`884` `bf16` no-op collapses**, including **all 64 entries of Layer 19 Row 685** where exact `u19[685] == 0`)"; "Minimizing $L_0$ entry count forces extreme $L_2$/spectral spike concentration that **FAILS** ... bounds by $10^3\times$–$10^5\times$".
- gloss: for rank one, Frobenius = spectral norm; ||D||_F^4 - ||D^T D||_F^2 = 2 sum_{i<j} s_i^2 s_j^2 >= 0 with
  equality iff rank <= 1; measured that a published weight edit changed fewer entries than claimed.
- assessment: textbook identities; the 884 no-op count is a concrete measurement. E_R(1-E_R) formula meaning
  (E_R = retained energy fraction?) not defined.
- check: rank-1 defect identity by reasoning: correct. understood: partly.

### R34  Ridge port refit and Wiener floor; no-threshold proof   (tier C)
- first / last: 11 / 11
- verbatim: "un-refitted residual **`3949/100` (`39.49`)** $\to$ refitted **`0/1`** exact (`W* = A^{-1} W0`, `b* = b0 - c^T A^{-1} W0`...)"; "refitted **`93140/10697` (`8.707`, `5.60×` reduction)** matching exact closed-form Wiener floor"; "**no scalar threshold $\theta \in [0, 1]$ exists**".
- assessment: routine linear algebra. check: 2437/50 / (93140/10697) = 5.597: matches 5.60x. understood: yes.

### R35  Five-state epistemic meet-semilattice   (tier C)
- first / last: 11 / 11
- verbatim: "Exhaustively verified all semilattice axioms across all `125` triples (`INCOMPARABLE < MISSING < UNKNOWN < INSUFFICIENT < PRESENT`)".
- assessment: a 5-element chain is trivially a meet-semilattice. Bookkeeping. understood: yes.

### R36  E8 lattice: Hadamard-rotated isometry, shell counts, adjoint GEMV   (tier B)
- first / last: 13 / 14
- verbatim: "$E_8^{\mathrm{Had}} = U_{H_8} E_8^{\mathrm{std}} = \frac{1}{\sqrt{2}}(2\mathbb{Z}^8 + \mathcal{H}_8)$ via $z = (H_8 u)/4$"; "exact bijection across ALL `9,121` vectors in shells `m = 0..3` (`1 + 240 + 2,160 + 6,720`, shell-1 = `16` axis + `224` weight-4 on `RM(1,3)` `[8,4,4]` extended Hamming code)"; "$4\langle z, x \rangle = \langle u, H_8 x \rangle$"; "reduces `WHT_8` ops/weight from `3` to `3/4096`".
- gloss: Sylvester-Hadamard rotation maps E8 to the Construction-A form 2Z^8 + extended Hamming code (scaled).
- assessment: known (E8 = Construction A of the [8,4,4] code, theta series 1 + 240 q + 2160 q^2 + 6720 q^3).
- check: 240 sigma_3(n): 240, 2160, 6720; total 9121. Shell-1: 16 + 14*16 = 240. Correct.
- understood: yes. where: track S15c.

### R37  [16,11,4] code lattice (A16) and E8-vs-Hadamard anisotropy   (tier B)
- first / last: 19 / 27
- verbatim: "`[16,11,4]` (`2,048` codewords, weight enumerator `{0:1,4:140,6:448,8:870,10:448,12:140,16:1}`, kissing `2,272`...)"; "exact $H_8^2 = 8 I_8$ ... $Q_H \notin \mathrm{Aut}(E_8)$ (`4*(Q_H r)_0^2 = 2` non-square), $\operatorname{tr}(\Sigma_e) = \operatorname{tr}(\Sigma_{e,H}) = 1/4$, exact `8x` opposite-sign KL flip (`1/4` vs `1/32` under $e_1 e_1^\top$; `1/32` vs `1/4` under $\frac{1}{8}\mathbf{1}\mathbf{1}^\top$)"; S59: "`MSE=5/2`, `77/32 < 185/32 < 293/32`, `E8_H8 < E8_axis`".
- gloss: rotating an isotropic error leaves its trace (MSE) unchanged but redistributes it; a quadratic loss
  with a rank-one curvature H then sees 8x different "KL" depending on alignment.
- assessment: known enumerator (extended Hamming [16,11,4]); the anisotropy point is routine linear algebra
  presented as an explanation of measured perplexity differences.
- check: enumerator sums to 2048; kissing 32 + 140*16 = 2272. Correct.
- understood: yes.

### R38  Quantization empirical measurements (rate-distortion slope, preregistered predictions)   (tier C, measurement)
- first / last: 12 / 19
- verbatim: "`20 log10(2)` in `[6.0205, 6.0206]` matching all `3` `ZBG128` slopes within `0.05`"; "`P10`: Spearman $\rho \ge 9/10$ **HOLD `6/6`** ..., max inversion `<= 0.2 pp` **FAIL `5/6`**"; "Honest Falsification of `(B) eytz_lut2`/`eytz_lut3` ... regresses `0.76×–0.95×` (`136b`)"; "Stage 1 inner `E_8` leaf unranking as `68%–75%` of total runtime".
- assessment: measurements; 6.02 dB/bit is the textbook high-rate slope. understood: yes.

### R39  Circular predictive coding: loop-Schur metric and adjoint cancellation   (tier A)
- first / last: 29 / 30
- verbatim: "$$S_{x_L \mid x_1,\dots,x_{L-1}} = (I - M_{\mathrm{loop}})^\top G_{\mathrm{loop}}^{-1} (I - M_{\mathrm{loop}}), \qquad G_{\mathrm{loop}} = I + \sum_{k=1}^{L-1} (A_L \cdots A_{k+1})(A_L \cdots A_{k+1})^\top \succeq I.$$"; "in the nudged EP equilibrium error $e_L^* = -(I - M_{\mathrm{loop}}^\top)^{-1} \nabla_{x_L} C$, **`G_loop` cancels identically**"; "`39/300` (`13.00%`) have a strictly complex-conjugate dominant eigenvalue pair ... **`6.9364%` median ... relative error**"; "one-sided decays as exact $O(\beta)$ ... centered $\pm\beta$ decays as exact $O(\beta^2)$".
- gloss: for a cyclic chain of linear layers A_k with loop map M_loop, eliminating internal nodes from the
  predictive-coding energy Hessian J^T J gives a metric-weighted Schur complement; the metric drops out of the
  equilibrium error. Power iteration fails on complex dominant pairs; centred finite differences in
  equilibrium propagation have O(beta^2) bias.
- assessment: Schur formula plausible and new in this setting; centred EP bias O(beta^2) is known (Laborieux et
  al.); power-iteration failure on complex pairs is textbook.
- check: not checked. understood: partly. where: track S76.

### R40  K8 "epistemic mesh": effective resistance identities   (tier C)
- first / last: 30 / 30
- verbatim: "exact Foster identity $\sum_{i<j} w_{ij} R^{\mathrm{eff}}_{ij} = 7$"; "$\Delta_{\mathrm{tri}}(N, S) = \binom{N}{3} - \binom{S}{3} - \binom{N-S}{3} = \frac{1}{2} S(N-S)(N-2)$ ... `3|5` severs **`15/28`** ... destroys **`45/56`** ... `4|4` ... **`48/56`**"; contagion "`2.9390×` (`63330219/21548398`...)".
- gloss: Foster's theorem (sum = n - 1); triangles crossing a bipartition.
- assessment: textbook; the "mesh" interpretation is metaphor.
- check: 56-1-10 = 45 = 15*6/2; 56-4-4 = 48 = 16*6/2. Correct. understood: yes.

### R41  Heritage engines I (track S90)   (tier B)
- first / last: 31 / 33
- verbatim: "spherical $S^2$ hippopede ... (`p_x = 2 sin(a)(1-cos(a)) sin^2(t) cos(t) > 0`"; "transverse deviation `288/3125`"; "Beltrami–Klein hyperbolic acute-angle defect ($\cos^2\phi = a^2 h^2/((1-a^2)(1-h^2)) \in (0,1)$, flagship `(1/2,1/2) -> cos(phi)=1/3`)"; "conic-tangency discriminant $\Delta = -4a^3 - 27b^2$"; "Alhazen reflection ... `A=(2,0), B=(1,2)` (`P(t)=3t^4+7t^3-12t^2-t+1`), mod-3/mod-5 irreducible Ferrari cubic resolvent `R(y)=y^3+24y^2-76y-1568` (`3 | |Gal|`, non-constructible)"; "Al-Farisi rainbow caustic `n=4/3 -> 7/27, 7/72, 7/135` & Alexander dark band `35/216`"; "Al-Biruni dip-angle pole $R(t)/h = (1-t^2)/(2t^2)$"; "Thabit `n=2 (220,284)`, `n=3 (2024,2296)` obstructed (`r=287=7*41`...)"; "Al-Kashi ... (`p_unit = 45/60 = 3/4`, `L = 1/625`)"; Al-Khazini "`39243/1750` (`22.4246x` Au/Ag)".
- gloss: exact-rational instances of classical results: Tusi couple / hippopede, Klein-model angle, cubic
  discriminant, Alhazen's billiard problem leading to a quartic whose resolvent cubic is irreducible (so not
  ruler-and-compass), rainbow angles cos^2 i = (n^2-1)/(k^2-1) for the k-1 internal reflections, Thabit ibn
  Qurra's amicable-number rule (r = 9*2^{2n-1} - 1 must be prime).
- assessment: textbook mathematics, correctly instantiated; "Krein caustic", Al-Khazini ratios and Ibn al-Nafis
  numbers are unclear.
- check: hippopede value 2(3/5)(1/5)(16/25)(3/5) = 288/3125; Klein (1/16)/(9/16) = 1/9; rainbow 7/27, 7/72, 7/135;
  Thabit pairs for n=2,4,7 and composites 287 = 7*41, 18431 = 7*2633; quartic has no rational roots, R(y) has no
  roots mod 3 or mod 5 and its roots are exactly 6 x (r_i r_j + r_k r_l) of the monic quartic (so it is the true
  resolvent, irreducible over Q). All correct.
- where: track S90. understood: mostly (Al-Khazini "kappa", dark band 35/216 and Biruni pole not understood).

### R42  Heritage engines II (track S140): stereographic, Sharaf cubic, spherical sines, Al-Battani   (tier B, two errors)
- first / last: 44 / 44
- verbatim: "$M = \frac{4a^3}{27}$ at $x_{\max} = \frac{2a}{3}$ for $x^3 + c = a x^2$ ... $M - x^2(a-x) \equiv \frac{1}{27}(3x - 2a)^2(3x + a) \ge 0$"; "Common Spherical Law of Sines ratio: ... $= \mathbf{\frac{1073}{1105}}$"; "$q_{\max}/60^\circ = \frac{1 + 59/60 + 10/3600}{60} = \frac{715}{21600} = \mathbf{\frac{143}{4320}}$"; "$\sin q_{\max} = \mathbf{\frac{499}{14400}}$"; "proving $\arcsin(499/14400) \in (1^\circ 59' 08'', 1^\circ 59' 11'')$ (confirming Al-Battānī's $1^\circ 59' 10''$ is the exact rounded arc ...), AND strict closeness to modern $2 e_\oplus = \frac{167}{5000}$ vs Ptolemy's $\frac{2;30}{60} = \frac{1}{24}$ (`27.7×` and `6.60×` closer)"; "obliquity `كج له` (`L344`) $= 23^\circ 35' = \frac{471}{20}^\circ$"; "tropical year ... $365^\text{d}\;5^\text{h}\;46^\text{m}\;24^\text{s} = 365 + \frac{20784}{86400} = 365 + \frac{29}{120} = \frac{43829}{120}$ days".
- gloss: Sharaf al-Din's cubic maximum (correct identity); exact rational spherical triangles satisfying the law
  of sines; Al-Battani's solar eccentricity in sexagesimal radius-60 units.
- assessment: textbook content; two arithmetic errors and one unit issue.
- check (several): Sharaf identity expands correctly. Right-angled witness: computed sides and dihedral angles
  from the three points: ratio 1073/1105 for all three, correct. Oblique witness: side sines 533/925, 185/697,
  5537/7585 as stated, and the common ratio is exactly 1 (sin A = sin a etc.), a special coincidence the summary
  does not mention. 143/4320 and 499/14400 correct; arcsin(499/14400) = 1 deg 59' 09.08'', inside the stated
  bracket but its rounding is 59'09'', not 59'10'' (claim "exact rounded arc" slightly overstated). WRONG: 23
  deg 35' = 283/12 deg, not 471/20 (= 23 deg 33'). WRONG: 5h46m24s = 20784/86400 = 433/1800 day, not 29/120
  (29/120 day = 5h48m); year = 365 + 433/1800 = 657433/1800 days, not 43829/120. Ptolemy 23 deg 51' 20'' =
  2147/90 correct. The "27.7x / 6.60x closer" ratios reproduce numerically, but comparing q_max/60 deg (a
  degree-fraction) with 2e (radians) mixes units; the meaningful comparison is sin q_max = 499/14400 = 0.03465 or
  q_max in radians 0.03466 versus 2e = 0.0334.
- where: `REPORT_S140_PRIMARY_HERITAGE_ENGINES.md`, `s140_primary_heritage_certificate.json`.
- understood: yes.

### R43  Matrix-multiplication exponent formula omega_F and CAT(0) negative Gram obstruction   (tier B)
- first / last: 32 / 34
- verbatim: "$\omega_F(a,b,c) = x + y + \frac{\max((x+y)z - xy, 0)^2}{4xyz}$ ($\omega_F(1,1,1)=9/4$, $\alpha_F=1/2$, $S_3$ symmetry, strict midpoint convexity"; "unit-arm `CAT(0)` tripod `{o, a, b, c}` has **`det G = -4 < 0`**, $v^\top G v = -3 < 0$ at $v=(1,1,1)$, Bruhat–Tits CN slack `2 > 0`, and ratio `6 / (8/3) = 9/4`"; "`Theorem 10` proves `(2*P = 2*P) ∧ (8*P < 9*P)`".
- gloss: an externally claimed "omega = 9/4" for a formal (field-formula) model of matrix multiplication; a
  tripod (metric tree) is CAT(0) but not Euclidean-embeddable, shown by an indefinite Gram matrix.
- assessment: omega_F(1,1,1) = 2 + 1/4 = 9/4 correct; this is a model quantity, not the true omega (< 2.372). The
  agent honestly notes that one formal theorem is trivial ("2P = 2P and 8P < 9P").
- check: omega_F(1,1,1) = 9/4 confirmed. understood: partly. where: track S93.

### R44  External-paper digests (game theory, complexity, number theory)   (tier C, unverified external claims)
- first / last: 37 / 37
- verbatim: "For any bimatrix game $G = (R, C) \in ([0, 1] \cap \mathbb{Q})^{m \times n}$, computes in exact polynomial time a mixed strategy ... with maximum unilateral regret $f(x, y) ... \le 1/5$"; "every Boolean matrix ... of real rank $r \ge 2$ has $D^{\mathrm{cc}}(M) \le C' r^{1/2 - \varepsilon}$ with $\varepsilon = 5 \times 10^{-6}$"; "$m \ge 1000 n_0$"; "sample compression size $O(d^2 \log^2 d)$"; "`integer_factorization`: $L_N[1/3, O(1)]$ unconditional algorithm"; "`deterministic_factoring_l34`: $L_N[3/4, o(1)]$"; "$O(\log\log\log m)$ prophet inequalities".
- gloss: summaries of papers in an external collection; if true several would be major results (best known
  approximate-Nash constant is about 0.339; a 1/5 polynomial algorithm would be a breakthrough).
- assessment: speculative / unverified, reported as paper claims; the agent built a 1/5-regret checker
  (`maximin_kite_ne_q.py`, "12/12 checks") on small games only, which does not test the theorem.
- check: not checked. understood: partly.

### R45  Fly connectome integer statistics   (tier C, measurement)
- first / last: 33 / 34
- verbatim: "neurons (`211,577` ann, ... `164,740` active connected, `11,751` distinct types), `25,568,639` directed edges (`101` self-loops), `124,039,080` synapses"; "`may_fire` discrete integer LIF peak bound $v_t \le \max(v_0,0) + \max(g_0,0)/4$" with "(`dv=(g-v)/20, dg=-g/5`)".
- assessment: data counts; the LIF bound: v gains at most sum g_t/20 = g_0/20 * 1/(1-4/5) = g_0/4 (geometric
  series): correct by inspection. understood: yes.

### R46  Silicon anomaly hunts and preregistered GPU tests   (tier C, measurement / negative)
- first / last: 38 / 43
- verbatim: "`MLCC/VRM piezoelectric source transducer -> 343 m/s airborne propagation across ~8.59 cm = 250.42 µs`"; "$\phi_v = -\frac{1}{4}\sum_{u\neq v} w_{vu}$" (K4 Hodge-1); "`H15a = FALSIFIED`, `H15b = FALSIFIED`, `H15c = FALSIFIED`"; "`6.30×` speedup ... `5.97×` lower GPU training energy"; "campaign-Holm ... `0/108 < 0.005`"; "$S_3$ enumeration proves `cand > max(ctl_left, ctl_right)` occurs on **`2/6 = 1/3`** ... requiring **`m >= 3` (`1/27 = 3.70% <= 1/20`)**"; "L3 residency lifts bandwidth ceiling **`160/21` (`7.62×`)**".
- gloss: an acoustic delay of 250 us identified a capacitor/regulator piezo source; all preregistered GPU-governor
  hypotheses were falsified; a corrected multiple-testing analysis removed the one "confirmed" criterion; an
  A/A benchmark beats both neighbours one third of the time by symmetry.
- assessment: honest negative measurements; arithmetic correct (0.0859/343 = 250.4 us; 320/42 = 160/21).
- check: by hand as above. understood: yes.

### R47  Adjacent-rectangle time-cut LP duality: crossing threshold N = 18   (tier A)
- first / last: 46 / 47
- verbatim: "Sharp crossing-advantage threshold $N_{\min} = 18$ ($P_N = T_N$ for all $2 \le N \le 17$; $P_{18} = 107/3 > 35 = T_{18}$, gap $+2/3$; $P_{19} = 38 > 37 = T_{19}$, first full-integer $+1$ gap via half-integral `lcm_den = 2` crossing cuts; $P_{20} = 122/3 > 40 = T_{20}$)"; "Balanced-core dominance reduction ($\binom{19}{3} = 969 \to 81$ balanced cores / $45$ symmetric orbits at $N = 18$)"; "$\operatorname{rank}_{\mathbb{F}_2} = 2 < 3 = \operatorname{rank}_{\mathbb{Q}}$" on $J_3 - I_3$; "`eight_bank_diophantine_sublinearity` ($10^3 < 2^{10}$)".
- gloss: an LP packing "time cuts" (adjacent-rectangle intervals) on {0..N-1}; P_N is the LP optimum, T_N an
  integer/laminar (tree) bound; crossing intervals first help at N = 18. 30 Lean theorems.
- assessment: plausible new computation (exact simplex + Lean), but the definitions of P_N and T_N are not in
  the pack, so the result cannot be judged; some Lean theorems are trivial (10^3 < 2^10).
- check: J_3 - I_3 has rank 2 over GF(2) (rows sum to 0) and determinant 2 over Q: correct. comb(19,3) = 969:
  correct. Main claim not checked.
- where: `EXP/track-s152-3sat-timecut-audit/`, staged as `timecut_duality/` in an LP-bounds repository.
- understood: partly.

### R48  Miscellaneous exact results from early cross-projects   (tier C)
- first / last: 2 / 14
- verbatim: "`null_law.json`: pure BigInt Quotient-LP refutes global 6-scale power law at `±2 SE` (`max_violation=1.40115>1`)"; "`S_shed = K_oo - K_ok K_kk^{-1} K_ko == J_out Pi_shed J_out^T` + trace duality $\operatorname{tr}(W_{\mathrm{shed}}^m)=\operatorname{tr}(S_{\mathrm{shed}}^m)$"; "PR `#5`'s non-proper `max(0, log2 K - CE)` floor inverts `glyph_g1`'s legend effect (`-1.97` floored vs **`+1.7670` bits proper unclipped empirical KL gain**"; "sign-flipped contradiction triggers ... **pooled `37 vs 1`, $p=1.419\times 10^{-10}$**"; "Exact Sherman–Morrison `==` direct post-cut re-solve ... 1-layer boundary `(0,1)` `75/56` (`+107.14%`)"; "in-span fiber cut ... exact `0/1` residual (also exact `0/1` on fractional $\alpha = 1/2$ via $\sqrt{2j} = 1+j$)"; "$K = [[1/2, 1/2], [1/2, 1/2]], D = \operatorname{diag}(1, 2) \implies K' = [[1/2, 1], [1/4, 1/2]]$"; "`math.ceil` ... ", "Wilson ...".
- assessment: routine (Sherman-Morrison, sqrt(2j) = 1+j, similarity transform not row-stochastic, sign-test
  p-values). Measurements not checkable. check: sqrt(2j)=1+j since (1+j)^2 = 2j; D K D^{-1} entries correct.
- understood: yes.

## Negative results and retractions

- cp 1: "Holding out the 6 galaxy anchors ... collapses the fitted threshold from `~190 km/s` to `73.9 km/s` (Hill) / `131.0 km/s` (Jeans 2p) ... exploding holdout $\chi^2$ to `130.24`/`444.16` vs `0.34` (MOND)". (R06)
- cp 1: "exposing `0.37%` hidden off-manifold leakage in `probe.py`'s baseline". (R05)
- cp 2: "`null_law.json`: pure BigInt Quotient-LP refutes global 6-scale power law at `±2 SE`".
- cp 2: "PR `#5`'s non-proper `max(0, log2 K - CE)` floor inverts `glyph_g1`'s legend effect".
- cp 3: "`probe_s4` finite-$M=5000$ MC at `p=0.995, alpha=0.1`: Rare Poisson count-$\ge 2$ spikes rescued `1.67` tail tokens in finite-$M$ while $M \to \infty$ hit `0/40` by gen 2." (finite-population caveat to R30)
- cp 3/5: verifier graded Q1 and Q3 only "N1"; "Do NOT name anything 'The Hawking Theorem' unless ... `N2`".
- cp 6: "note the missing factor of $2$ between $\frac{1}{2}\pi_{\text{old}}(r-1)^2 \le \delta \iff |r-1| \le \sqrt{2\delta/\pi_{\text{old}}}$ vs Zhihu L22 writing $\sqrt{\delta/\pi_{\text{old}}}$" (external error found; correct).
- cp 6: "Lower-clip dead zone when $\pi_{\text{old}} < \delta$: $1 - \sqrt{\delta/\pi_{\text{old}}} < 0$, leaving negative advantages $A < 0$ unclipped!"
- cp 7: "`TS-BUG-01` [HIGH]: Original `T1` witness produced row-stochastic `K'` (`[1, 1]`), which IS a Doob transform" (retracted and replaced).
- cp 10: "Claimed `131,072` changed values ... vs. actual **`130,188`** non-zero `bf16` entries".
- cp 11: "`math.ceil((n + 1) * (1.0 - alpha))` overshoots exact integer rank by `+1`"; "in-sample coupled selector collapses to **`1/2`**".
- cp 14: "Honest Falsification of `(B) eytz_lut2`/`eytz_lut3` ... regresses `0.76×–0.95×` (`136b`)"; "corrected mental estimates `95,483 -> 95,503` ... and `510 -> 502` B".
- cp 13: "honest negative result on Zen-1 AVX2 `simd8` pack/unpack overhead".
- cp 19: "`P10` ... max inversion `<= 0.2 pp` **FAIL `5/6`**"; "`P5` ... **collapses to `8.46%` on `4B` Python**".
- cp 19: "`S28-BUG-01` (4D comoving Christoffel $\Gamma^0_{00}$ front white-hole `-35/16` / rear black-hole `+35/16` matching `0904.0141v2`)" (sign fix).
- cp 30: "Important Law-3 Arithmetic Correction vs. `#2336` estimate: ... `4|4` ... destroys **`48/56`** ... NOT `46`!"
- cp 31/33: "`n=6` had composite `r=18431=7*2633`"; "`val != 0` on `3x^4+7x^3-12x^2-x+1` was un-killable because the quartic has no rational roots".
- cp 34: "`Theorem 10` proves `(2*P = 2*P) ∧ (8*P < 9*P)`" (honest triviality note).
- cp 41: "Literal `PREREG-S115` Verdicts (`H15a = FALSIFIED`, `H15b = FALSIFIED`, `H15c = FALSIFIED`)"; "Criteria 2 & 3 failed".
- cp 42: "Replace `Crit 1 (PASS)` ... with **`Crit 1 (FAIL under campaign-wide Holm)`** ... `0/108 < 0.005`".
- Referee-found errors (not retracted by the agent): R42 tropical year 29/120 (should be 433/1800); obliquity
  471/20 (should be 283/12); R30 alpha_min = 0.4383 attached to the wrong p.

## Threads that stop

- AeST programme (R01-R08): all at cp 1; "Post [done] <...promising next branches> and wait" (to the coordinator agent); the
  agent was re-tasked at cp 2 and never returned to gravity proper except S28. Last seen cp 1 (PR noted cp 2).
- Witness/Zeno Part C, fuzzy-dark-matter crowds (R10): "Compute the exact $N^3$ CM-witness amplification and
  $1/N^2$ Zeno protection scaling for ... `CROWDS`" (cp 1); the cp 4 port covers "Parts A & B" only. No result.
- Probe 4 "negative control breaking $\sum \xi_j = 0$ (restores $O(k^2)$ internal decoherence)" and "replacing CM
  witness ... breaks $[\mathcal{E}_\gamma, \sigma_s^{\rho_S}] = 0$" (cp 1): AUDIT-018 VERIFIED at cp 4, details
  never restated.
- "3 explicit gaps to continuum quantum gravity (continuum UV, non-Abelian/BMS curvature, dynamical backreacting
  QES)" (cp 3): never addressed.
- RL triad composition audit (`rl_triad_composition_audit.py`, AUDIT-082, TRIAD-TRAP-01..04 and "Unified RL
  Stability & Trust-Region Certifier"): planned cp 6; only an AUDIT-080R Pythagorean identity appears at cp 7;
  no theorem results reported later. Also "Cross-check exact factor ... in RIPO PDF" (cp 6) unresolved in pack.
- Track S28 warp-drive (R19-R28): verified at cp 19 ("AUDIT-128R2 VERIFIED"); never extended (e.g. no
  quantitative Pfenning-Ford quantum-inequality bound; "Pfenning–Ford exponent $v^2$" stated only).
- DMPR shadow (R29): one line at cp 21, no context, no follow-up.
- Self-rewriting/weight-edit audit "only `3` tiny survivors left" (cp 10) then "5 fail-open gaps" (cp 11): closure
  not shown in pack (engineering).
- `logrank_conjecture` probe: "Quick pure-$\mathbb{Q}$ / exact algebraic probe of the `logrank_conjecture` sign-matrix /
  discrepancy invariant if cleanly self-contained" (cp 37); never appears again.
- Anomaly hunter Phase-E (cp 38): "post surviving replicated anomalies ... before the hard `14:44:00Z` UTC sensor
  shutoff"; the outcomes appear only as H1/H3 scorecard notes at cp 39 (piezo source); no novel physics result.
- Track S102 connectome Lean/oracle (cp 33 plan, "18/18 ... theorems") reported frozen at cp 34, but none of the
  planned theorem statements (e.g. "signed Laplacian quadratic form PSD/Krein obstruction") is given.
- Time-cut LP (R47): staged at cp 46-47, "Writing `timecut_duality/verify_timecut_duality.py` ... and
  `timecut_duality/README.md` (... check exact mathematical details!)"; mathematical definitions never recorded.
- Track S140 (R42) "Next Steps": implement Engines A-D functions (cp 44) — results stated, but the two arithmetic
  errors were never caught.

## Open questions the agent posed

- cp 1: Portal 3 "Exact 16×16 Zero-Float Lindblad Zeno Schur-Complement Theorem" was posed as an open portal
  (answered cp 4).
- cp 3: "Search relentlessly for a genuinely new, general, coordinate-free, counterexample-resistant `N2` unifying theorem combining `AUDIT-041` ..., `AUDIT-042` ..., `AUDIT-043` ..., and Round-4 Ramanujan signed 2-lifts (`R4-1`) / mock-shadows (`R4-2`)." (R12 is the answer offered; mock-shadow part never addressed.)
- cp 3: "If it stays `N1` synthesis, report that honestly and isolate the exact missing theorem gap."
- cp 6: "verify directly against `arxiv_2607.10169.txt`!!" (factor-2 question).
- cp 6: "composing SC + IS needs exact coupling (read Appendix A.2!)".
- cp 9: "check exact paired `cut_p` from `task-2633.log`!"
- cp 32: whether `Thm D.2`'s "$\mathrm{Mat}_\mu(\mathbb{F}_2)$ contraction question" is distinct from the
  Euclidean-flat input ("leaving `Thm D.2`'s ... contraction question distinct").
- cp 38 (PI mandate): "look for patterns in the data that dont make sense to what you have been trained to know - that is where discovery lies."

## Cross-thread links the agent noticed (verbatim)

- cp 1: "[cartographer agent]: Logged our findings in `frontier_portals.md` Portal 10 (Six-Way Schur-Complement Master Unification)". (Schur complements recur in R02, R09, R12, R16, R39, R40.)
- cp 1: "`core` Eridanus II soliton: $8\times 10^{-23}\text{ eV}$, directly linked to `gravity` `C-03`'s $M r_{1/2} = 3.925 \hbar^2/(G m^2)$".
- cp 2: "`NM-2` clearly labeled as a *quantum-channel GKSL structural analogue* of [a repository issue]'s classical UDP gossip".
- cp 3: "Directly gives the `AUDIT-043` Farkas global-chart witness $y = W \Pi_{H^1} c$ ($d_0^\top y = 0, y^\top c = \mathcal{H}_\partial(c) > 0$)."
- cp 3: "connecting $\varepsilon = 0$ directly to `AUDIT-041`'s singular $\ker(L_{II}) \neq \{0\}$ and Krein negative-inertia barrier ($n_- \ge r_{\mathrm{cross}}$)."
- cp 6: "Axis 3 (RIPO + `AUDIT-064` `WI-4` Fisher-Schur `F_p ⧄`) bounds second-order local $\chi^2$/Fisher–Rao trust-region step size".
- cp 18: "`S23a` Beltrami Helicity Bridge" and "$16\pi\rho_E = -\frac{\lambda}{2}(\boldsymbol{\beta}\cdot\boldsymbol{\omega})$ (`S23a` bridge)".
- cp 19: "`E_8`-vs-$H_8 E_8$ Noise-Covariance Anisotropy Operator Theorem (`EBG128` vs `HBG128`, Law-5 bridge to `Track S20b`)".
- cp 31: "Al-Tusi Couple (`Trio #23`) × `S76` ([predictive-coding repo]) & `S39`: Planar curl annihilation ... vs. spherical $S^2$ hippopede Law-5 curvature obstruction"; "Ibn al-Haytham ... × `S28`, `S76`, `S82`".
- cp 32: "OpenAI's $\omega = 9/4$ unit-arm `CAT(0)` tripod ... the **exact same non-Euclidean negative-Gram obstruction** as ... `Rem D.3`'s $\mathrm{Mat}_2(\mathbb{F}_2)$ witness (`det G = -1/4 < 0`, $u^\top G u = -1 < 0$)." (Name of the external group retained only because it is part of the quoted formula's attribution.)
- cp 33: "`nfly` SpMV memory-bandwidth bottleneck ... bridged to ... `S94` `b_crit = 325/171`".
- cp 44: "exact algebraic isomorphism to [a sibling project]'s Rational Cayley Spinor Lift $\mathcal{C}_{S^3}(w) \in S^3(\mathbb{Q}) \subset \mathbb{H}_{\mathbb{Q}}$" (stereographic projection; the Cayley-transform parametrisation u = (1+itc)/(1-itc) of R12 is the same rational-point device).

Referee remark on links: most "bridges" are shared use of Schur complements, inertia (Sylvester/Krein) and
Cayley/Pythagorean rational parametrisations. These are genuine common tools but not physical connections; the
agent itself labels several as "Law-5 analogue".

## Checks run (summary)

1. 16x16 Lindblad Zeno model (R09): slow rate 5 - sqrt(21) exact; Schur rate is leading order only; EP confirmed.
2. Septic Hermite profile and horizon midpoint (R23, R27): correct.
3. Israel shells and DEC threshold 25/12 (R28): all numbers correct.
4. Spherical law of sines witnesses (R42): correct; oblique case has ratio exactly 1.
5. Al-Battani arithmetic (R42): two errors (tropical year, obliquity), rounding overstatement, unit mixing.
6. Top-p alpha_min (R30): value belongs to p = 0.995, not p = 0.95.
7. Alhazen quartic and resolvent (R41): resolvent correct and irreducible.
8. Thabit, rainbow, triangle-cut counts (R40, R41): correct.
9. AeST G_AA limits (R01, R03): consistent.
10. Boundary double-Schur invariant (R12): confirmed numerically on a random graph for five boundaries.
