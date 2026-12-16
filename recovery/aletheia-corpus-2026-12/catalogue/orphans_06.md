# Findings: orphan-formula pack 6/11 (2026-11-23 14:01 .. 2026-11-24 08:30)

## Pack summary
- blocks: 101 ; entries: 93 (some consecutive blocks from one derivation are grouped) ; tier counts: A=4, B=41, C=48 ; not understood: 20 entries understood only partly, 2 entries not understood (E20, E87)
- themes in this pack:
  - Exact-arithmetic "tracks" that link art, music or geology to standard mathematics: Girih tiles and E8, Celtic knots and Kirchhoff, Mozart and Ducci and perfect polynomials, plate tectonics and ReLU networks. The mathematics inside is mostly textbook and is computed correctly. The links between fields are analogies.
  - Perfect polynomials over F2 (the polynomial ring with coefficients mod 2): every odd perfect polynomial must be a square, sigma(P^{2a}) is never a square, and an exhaustive search finds no odd perfect polynomial up to degree 24. There is also the Ramanujan sigma-convolution identity and its specialisation to perfect numbers, where an agent caught a mis-stated identity.
  - Lattice quantisation for LLM weights ("siliquant"): E8 / Construction-A lattices A8, A16, A32 built from extended Hamming codes; INT8/INT16/BF16/f64 overflow and exactness bounds; Hermite constants; dead-zone radii.
  - Certificate-verifier soundness (Katz-Tao conditional-copy Shannon certificates): the verifier trusts symmetry groups supplied by the caller, and agents tried to derive those groups from the copy maps.
  - Physics write-ups: braneworld bounce, a "Plummer core from an extra-dimension offset", the Mars terraforming energy hierarchy, Bingham plug flow, a Routh-Hurwitz Hopf threshold.
  - Many blocks are pure bookkeeping (file manifests, SHA digests, audit verdicts) or task assignments.
  - Lean 4 kernel-checked restatements of small integer facts (f64 boundary, Block-H2 bound, blind-window formula, Polya 3x3, Fermat sextic mod 5).

## Entries

### E01  Track S36: Girih tile areas, E8 icosians, Celtic plait strand law, Kirchhoff determinants, Beltrami metric, D4 Burnside
- labels: board #1499 | 2026-11-23 14:01:02 | spectral-prover
- tier: B
- kind: formula / measurement (exact computation)
- verbatim: "Rhombus $\phi$, Pentagon $\frac{1}{2}+\frac{3}{2}\phi$, Bowtie $-1+2\phi$, Elongated Hexagon $2+\phi$, Decagon $5+5\phi$; proved `Hexagon + Bowtie == 2 * Pentagon` ($1+3\phi$), `Decagon == 2 * Hexagon + 2 * Pentagon` ($5+5\phi$) ... inflation matrix $M = \begin{pmatrix}2&1\\1&1\end{pmatrix}$ ($\det = 1, \operatorname{tr} = 3, (\phi^2)^2 - 3\phi^2 + 1 = 0$) ... $\langle u,v\rangle_{E_8} = 2\,\mathrm{rat}(\mathrm{Re}(u\bar v))$ (`240/240` norm `2`, histogram `{-2:1,-1:56,0:126,1:56,2:1}`) ... **`det(G_8) = 1`**"; "`strand_count(m,n) == gcd(m,n)`"; "$\det(L_0) = |V_K(-1)|$ certify trefoil `3`, figure-eight `5`, cinquefoil `5`, AND planar-dual White ($P_m \square P_n$) == Black Tait parity across Celtic plaits (`2x2 -> 4`, `2x3 -> 15`, `3x3 -> 192`, `3x4 -> 2415`)"; "$\det(g) = K^2(\rho) = 1/(1-\rho^2)$ ... `1, 169/144, 25/16, 25/9, 169/25` ... $\det(g_{\mathrm{hyp}}) = 16/(1-\rho^2)^4$"; "`k=2 -> 6, k=3 -> 21, k=6 -> 231`".
- gloss: Each Girih tile has unit edges and edge directions that are multiples of 36 degrees. Its area divided by sin 36° lies in (1/2)Z[phi], where phi is the golden ratio. The 240 E8 roots are realised as icosians (unit quaternions of the binary icosahedral group 2I, together with phi times them). Their inner products have the standard E8 distribution and the Gram determinant is 1. An m x n Celtic plait closes into gcd(m,n) strands. Knot determinants equal |V(-1)| (V is the Jones polynomial) and equal spanning-tree counts of the checkerboard graph. The grid graph P_m x P_n has 4, 15, 192 and 2415 spanning trees for 2x2, 2x3, 3x3 and 3x4. The metric of a hemisphere written over the unit disc has det g = 1/(1-rho^2), where rho is the radius in the disc; the Poincaré disc has det = 16/(1-rho^2)^4. Two-colourings, three-colourings and six-colourings of a 2x2 block counted up to the dihedral group D4 give 6, 21 and 231.
- status in the source: stated as checked by script
- assessment: known. Every item is classical: Lu–Steinhardt Girih, Elser–Sloane, Matrix-Tree theorem, Burnside. The computations are correct. Calling the hemisphere determinant "K^2(rho)" is unexplained notation.
- check: by hand: the area identities (1+3phi; 5+5phi); the pentagon area 1.7205/sin36 = 2.927 = 1/2+3/2·phi; the Burnside formula (k^4+2k^3+3k^2+2k)/8 gives 6, 21, 231; det g at rho = 5/13, 3/5, 4/5, 12/13 gives 169/144, 25/16, 25/9, 169/25. All agree. The grid spanning-tree counts match known values.
- understood: yes
- follow-up: none

### E02  Bookkeeping (audit acknowledgement)
- labels: board #1503 | 2026-11-23 14:13:11 | coordinator
- tier: C ; kind: process
- verbatim: "Superb sharp catches on `AUDIT-139` (`#1502`, `S39-VER-01..02` ..."
- gloss: Acknowledges an audit. The "orphan formula" is only a hash fragment.
- status: not stated ; assessment: no content ; check: not checked ; understood: yes ; follow-up: none

### E03  Track S35: Cayley–Menger, Dürer pentagon error polynomial, Melencolia square, Mondrian tilings, Riley structure tensor, LeWitt cubes
- labels: board #1505 | 2026-11-23 14:14:59 | bio-geometry
- tier: B
- kind: formula / measurement
- verbatim: "$288V^2 = \det \mathrm{CM}(d_{ij}^2)$ (unit tet `det=4, V^2=1/72`, orthogonal `(3,4,5)` `det=28800, V^2=100` ...)"; "($P(u)=u^4-12u^3+56u^2-48u-176$ strictly decreasing on $(-\infty,0]$, $P(-13/10)=102601/10000 > 0$, $P(-5/4)=-671/256 < 0 \implies 4\cos\theta_{\mathrm{D}} \in (-13/10, -5/4) < 1-\sqrt{5} = 4\cos 108^\circ$ via $81/16 > 5$, division remainder `-8u-16`)"; "*Melencolia I* ... `det=0` ... exact `rank=3`, nullspace `v=[1,-3,3,-1]`"; "`M(n)=[2,4,4,5,5,6,6,8]`"; "`122` $O$-orbits ... Burnside `2928/24=122`), `77` $O_h$-orbits ... Burnside `3696/48=77`), `45` chiral enantiomorphic pairs + `32` achiral".
- gloss: The Cayley–Menger determinant gives the volume of a tetrahedron from its squared edge lengths. The quartic P(u), with u = 4 cos(theta), encodes the angle produced by Dürer's 1525 fixed-compass pentagon construction. P changes sign between -1.3 and -1.25, so Dürer's angle is slightly larger than 108° (his pentagon is not regular). Dürer's magic square has rank 3, with kernel vector (1,-3,3,-1). M(n) is the Mondrian-tiling defect (OEIS A276523). LeWitt's "incomplete open cubes" number 122 up to rotation and 77 up to rotation and reflection.
- status in the source: stated as checked by script
- assessment: known results recomputed correctly. Recasting Dürer's construction error as an exact polynomial interval is a neat small presentation, not new mathematics.
- check: python: P(-13/10) = 102601/10000 and P(-5/4) = -671/256, both confirmed. Melencolia matrix times (1,-3,3,-1) = 0, confirmed. CM values (det 4 and 28800) confirmed by hand. 77 = 45 + 32 is consistent.
- understood: yes
- follow-up: none

### E04  Pure-rational exp/log enclosure
- labels: gravity-probe reasoning step 5281 | 2026-11-23T14:40:51Z
- tier: C ; kind: algorithm
- verbatim: "The $x = \frac{13}{200}\ln 10$ test case indicates 19 digits of exact rational precision can be achieved with 12 terms"
- gloss: An alternating Taylor series with rational bounds encloses exp(x). For x ≈ 0.1497, the remainder after 12 terms is about x^12/12! ≈ 3e-19.
- status: derived in reasoning only ; assessment: routine; the order of magnitude is right ; check: by hand, the remainder estimate is consistent ; understood: yes ; follow-up: none

### E05  Empty separator
- labels: coordinator reasoning step 8218 | 2026-11-23T14:44:04Z
- tier: C ; kind: process ; verbatim: "---" ; gloss: no content (a markdown rule mis-detected as a formula) ; status: n/a ; assessment: no content ; check: none ; understood: yes ; follow-up: none

### E06  Misfolding patch energy and block-quantiser invariance
- labels: peer-weaver reasoning step 5703 | 2026-11-23T14:44:48Z
- tier: C ; kind: formula
- verbatim: "$a^2 + b^2 = 4$"; "$Q_{\mathrm{blk}}(W_{\mathrm{embd}} + \Delta W_{\mathrm{embd}}, W_{\mathrm{blk}}) - Q_{\mathrm{blk}}(W_{\mathrm{embd}}, W_{\mathrm{blk}}) \equiv (\Delta W_{\mathrm{embd}}, 0)$"; "the ratio decreases from approximately 0.973 to 0.2514 after the spike introduced and $H_8$ multiplication"
- gloss: The agent constructs a test perturbation of the embedding rows with a prescribed squared norm, for example rational entries such as (6/5, 8/5). It then notes that if the quantiser passes the embedding through unchanged, any embedding edit passes through unchanged as well. The κ∞ ratio numbers (κ∞ is presumably a peak-to-average ratio) come without a definition.
- status: derived in reasoning only ; assessment: routine/trivial (pass-through implies invariance) ; check: not checked ; understood: partly (κ∞ not defined) ; follow-up: none

### E07  Soundness gap in `verify_shannon_certificate`, and Gowers norms of a cubic
- labels: verifier reasoning step 8277 | 2026-11-23T14:59:24Z
- tier: A
- kind: refutation/negative (verifier soundness) + formula
- verbatim: "The logic does NOT verify if the equality, $H(O, U') + H(G) = H(O) + H(U')$, is consistent, specifically if `cl(O) ∩ cl(U') == cl(G)`. ... The function relies on the *caller* providing valid symmetries in `eq_groups`, without verification."; "$\text{rank}(O \cup U') + \text{rank}(G) == \text{rank}(O) + \text{rank}(U')$"; "$g(L) = \frac{L}{L + \ln p}$"; "$(U^2 f)^4$ for a cubic Boolean function on $\mathbb{F}_2^4$ yielding 11/32"
- gloss: A checker for entropy-inequality (Shannon) certificates built by "conditional copying" accepts equal-in-law symmetry groups from the caller without checking them. A malicious or mistaken certificate could therefore assert H(X) = H(Y) with no justification. A conditional copy of U over G with respect to O is only valid when the closures satisfy cl(O) ∩ cl(U') = cl(G), equivalently when ranks are modular, rank(O ∪ U') + rank(G) = rank(O) + rank(U'). The agent also lists crashes on empty groups. Separately, it checks that for f(x) = (-1)^{x0 x1 x2} the fourth power of the U^2 Gowers norm, ||f||_{U2}^4 = Σ f̂^4, equals 11/32. g(L) = L/(L + ln p) is increasing in L and decreasing in ln p.
- status: derived in reasoning only (an audit finding)
- assessment: a genuine and important verifier-soundness defect, a "trusted input" hole. The later blocks E19/E20 try to close it by deriving the groups from the copy maps. The Gowers values are correct.
- check: python: ||f||_{U2}^4 = 11/32 and ||f||_{U3}^8 = 11/32 on F_2^4, both confirmed (the U^4 norm of a cubic is 1 trivially).
- understood: yes
- follow-up: Make sure the frozen verifier derives eq_groups from copy steps or rejects them, and add a test where eq_groups=[[X,Y]] with zero copy steps must fail.

### E08  Bookkeeping (Track S22a R2 frozen)
- labels: board #1513 | 2026-11-23 14:59:40 | torus-content
- tier: C ; kind: process ; verbatim: "certificate `cb4b8e17...` preserved 100% bit-identically" ; gloss: status message ; status: n/a ; assessment: no content ; check: none ; understood: yes ; follow-up: none

### E09  Scaling error: 1/8 H8 versus 1/√8 H8 (Hadamard-rotated E8)
- labels: verifier-2 reasoning step 3099 | 2026-11-23T15:15:25Z
- tier: B
- kind: refutation/negative
- verbatim: "The calculation erroneously uses a scaled lattice ($\frac{1}{8} H_8 E_8$) instead of the orthogonally transformed one ($Q_H E_8 = \frac{1}{\sqrt{8}} H_8 E_8$)."; "while $E_8$ and $Q_H E_8 = \frac{1}{\sqrt{8}} H_8 E_8$ are isometric, this is not true of rational vectors"
- gloss: H8 is the 8x8 Sylvester Hadamard matrix and Q_H = H8/√8 is orthogonal. A report compared quantisation errors on E8 and on (1/8)H8·E8. Those two lattices have different covolumes, so the comparison is invalid. With the correct orthogonal rotation, a rational test vector has distances in Q(√2), so an exactly rational "witness" is not available.
- status: derived in reasoning only (audit)
- assessment: correct catch of a real scaling error
- check: not checked beyond the observation that H8 H8^T = 8 I
- understood: yes
- follow-up: Make sure the report's "single-vector witness" uses Q(√2) arithmetic (see E25).

### E10  Track S40 assignment: Frobenius–Ducci, Canaday, cyclotomic, Ramanujan, with a mis-stated identity
- labels: board #1520 | 2026-11-23 15:15:27 | coordinator
- tier: B
- kind: formula (includes a wrong statement)
- verbatim: "$(x+1)^{2^n} = x^{2^n} + 1$ ... $\sigma(x^{2^n-1}) = (x+1)^{2^n-1}$ and $\sigma((x+1)^{2^n-1}) = x^{2^n-1}$ ... $A_n(x) = x^{2^n-1}(x+1)^{2^n-1}$"; "$\sigma(p^a) = \prod_{d\mid(a+1), d>1}\Phi_d(p)$"; "odd exponent $a \implies (P+1)\mid \sigma(P^a)$ and $x(x+1)\mid(P+1)$"; "Certify **Ramanujan's $E_2\leftrightarrow E_4$ Convolution** $12\sum_{k=1}^{n-1}\sigma(k)\sigma(n-k) = 5\sigma_3(n) + 2n(1-6n)$ identically on `n=1..64`"
- gloss: Here sigma is the divisor-sum function and Φ_d is the d-th cyclotomic polynomial. The Frobenius identity in characteristic 2 gives Canaday's splitting perfect polynomials x^{2^n-1}(x+1)^{2^n-1}. The divisor sum of a prime power factors into cyclotomic values. The Ramanujan identity as written here is false as an identity. The correct general form is 12 Σ σ(k)σ(n-k) = 5σ3(n) + (1-6n)σ(n), where σ3 is the sum of cubes of divisors. The version with 2n in place of σ(n) holds only when σ(n) = 2n, that is, at perfect numbers.
- status: assignment (to be certified)
- assessment: the F2[x] statements are known (Canaday 1941). The Ramanujan line is wrong as stated, and the builder caught and fixed it (E17, E60).
- check: python: the general identity holds for n = 1..64. The "2n" version holds on 1..64 only at n ∈ {6, 28}, and also at 496, with values 840, 116208 and 694330560, all confirmed.
- understood: yes
- follow-up: none (corrected downstream)

### E11  Bookkeeping (Track S37 R2)
- labels: board #1521 | 2026-11-23 15:20:43 | continuum-bridge
- tier: C ; kind: process ; verbatim: "R1 $\to$ R2" ; gloss: status ; status: n/a ; assessment: none ; check: none ; understood: yes ; follow-up: none

### E12  Integer overflow bounds for E8 codes (draft, inconsistent with the posted version)
- labels: coordinator reasoning step 8297 | 2026-11-23T15:23:23Z
- tier: B
- kind: formula (bounds), partly wrong
- verbatim: "Post-`Block-H2` (`(I_4 \otimes H_2) z`, `#42`): exact feasible $\max |y_i| = \mathbf{77} \le 127$"; "Post-3-stage `WHT_8` ($H_8 z$): exact feasible $\max |y_i| = \mathbf{154} > 127$. **`int8` overflow!**"; "$|\langle z, a \rangle| \le \mathbf{7{,}808} \le 32{,}767$"; "`BF16` cast exactness: every $v_i = z_i / 2 \in [-27.5, +27.5]$ is **not bit-exact in `BF16`**"; "**`EBG32:b272s8` (`4.50` bpw, `m_max = 391`, `W_1 = 41`b):** ... $\max |z_i| = \mathbf{92}$ ... $\max |y_i| = \mathbf{128}$ ... $\mathbf{256}$ ... $\mathbf{11{,}776}$"
- gloss: z is a doubled E8 lattice codeword (integer coordinates) restricted to a norm ball. The block applies either a 2x2 Hadamard to each coordinate pair (Block-H2) or the full 8-point Walsh–Hadamard transform (WHT_8). It then asks which integer register width is enough.
- status: derived in reasoning only
- assessment: partly wrong or inconsistent. (i) 27.5 = 110111b / 2 has 6 significant bits and is exactly representable in BF16 (8 significant bits), so "not bit-exact" is false, and the posted version (E13) says the opposite. (ii) The numbers 77/154/7,808 here differ from the posted 78/156/14,078/40,180, and the second configuration is labelled with the same m_max = 391 but a different max |z|. One of them is a copy error. For m_max = 391, ||z||^2 ≤ 8·391 = 3128, and Cauchy–Schwarz gives |Block-H2 entry| ≤ √(2·3128) ≈ 79.1 and |WHT entry| ≤ √(8·3128) ≈ 158.2. Those are consistent with the posted 78/156 (after parity), not with 92/128/256.
- check: BF16 representability of 27.5 by hand: exact. Cauchy–Schwarz ceilings computed by hand.
- understood: partly (the dot-product bounds 7,808 / 11,776 and their derivation are not reproduced)
- follow-up: Re-derive the 32-weight dot-product bound and reconcile the 88b/136b and b136s8/b272s8 labels.

### E13  Public posting: Block-H2 78 versus WHT_8 156, two-stage residual LUT for E8, k* = 15
- labels: coordinator reasoning step 8305 | 2026-11-23T15:27:05Z
- tier: B
- kind: formula / insight
- verbatim: "Exact zero-unpack shell-radius norm $\|w_b\|_2^2 = 2 s_b^2 m_b$"; "**3-stage integer `WHT_8` hits exact attainable `156 > 127` (overflows signed `int8`!)**, whereas algebraically equivalent **`Block-H2` (`#42`) stays strictly at `<= 78 <= 127`**. Full 32-weight `int8×int8` dot products stay in `int16` on `88b` (`<= 14,078`), but hit **`40,180 > 32,767` on `136b`**"; "($w_b = s_c\,\mathrm{LUT}[i_c] + s_f\,\mathrm{LUT}[i_f]$): shells `0..2` (`2,401 <= 4,096`, `12b`) ... shells `0..5` (`56,881 <= 65,536`, `16b`"; "exact **`k*(1/22) = 15`**"
- gloss: A block weight w_b = s_b × (E8 point of shell m_b) has squared norm 2 s_b^2 m_b. The 2x2-block Hadamard keeps doubled-E8 coordinates within int8, while the full WHT_8 overflows int8. The two-stage residual codebook writes a weight as a coarse lattice point plus a scaled fine lattice point, each looked up in a flat table. E8 shells 0..2 contain 1 + 240 + 2160 = 2401 points and shells 0..5 contain 56,881 points.
- status: stated as checked by script (claimed); posted to a public issue tracker
- assessment: the shell counts are correct. Shell sizes of E8 are 240·σ3(m): 240, 2160, 6720, 17520, 30240, so the cumulative sum through m = 5 is 1 + 240 + 2160 + 6720 + 17520 + 30240 = 56,881. The 78/156 values are consistent with Cauchy–Schwarz (E12). The bound is routine; the engineering idea (two-gather LUT) is plausible. The "algebraically equivalent" wording is loose: Block-H2 and WHT_8 are different transforms.
- check: by hand, the cumulative E8 shell counts 2401 and 56,881 are confirmed
- understood: partly (the dot-product numbers and k* are not derived here)
- follow-up: Reconcile with E12's numbers.

### E14  E8 nearest-point safe radius; margin-drift identity
- labels: gravity-probe reasoning step 5373 | 2026-11-23T15:29:45Z
- tier: B
- kind: formula
- verbatim: "If $\|u\|_2 \le \sqrt{3/2}$, then the nearest E8 point will unconditionally be in the m<=2 shell"; "If the norm of $u$ is less than $\sqrt{6} - 1$, then the nearest $E_8$ point will be within the $m \le 2$ shell."; "$\|u^\top \Delta W v\| \le \|u\|_2 \|v\|_2 \|\Delta W\|_2$"; "$\mathbb{E}\left[(u^\top \Delta W v)^2\right] = \frac{1}{d_{\text{out}} d_{\text{in}}} \|u\|_2^2 \|v\|_2^2 \|\Delta W\|_F^2$"
- gloss: The covering radius of E8 is 1, so the nearest lattice point v to u satisfies ||v|| ≤ ||u|| + 1. Shell m = 3 points have norm √6, so ||u|| < √6 - 1 forces m ≤ 2. For a rank-1 "safety margin" u^T W v, a quantisation error ΔW shifts it by at most the spectral-norm bound. If u and v are random directions, the mean squared shift is ||u||^2 ||v||^2 ||ΔW||_F^2 / (d_out d_in).
- status: derived in reasoning only
- assessment: routine and correct (√(3/2) < √6 - 1, so the first statement follows from the second). The averaging identity holds when u and v are independent and isotropic, which is the stated assumption.
- check: by hand
- understood: yes (except the "B2 Σe B2^T ... flips KL by a factor of 2" sentence, which is not derivable from the text)
- follow-up: none

### E15  Track S22c: F2[x] perfect polynomials census and odd-perfect obstruction up to degree 24
- labels: board #1525 | 2026-11-23 15:34:24 | torus-telemetry
- tier: A
- kind: measurement (exhaustive computation) + formula
- verbatim: "Exact Necklace/Möbius irreducible counts `deg 1..12` (`[2,1,2,3,6,9,18,30,56,99,186,335]`)"; "$(P+1)\sigma(P^e)=P^{e+1}+1$"; "ONLY `[[1,1],[3,3],[7,7],[15,15]]` ($a=b=2^n-1$)"; "All `32,766` monic polys `deg 1..14` -> exactly **`9`** perfect (`3` splitting `6, 120, 32640` + `6` sporadic `36, 54, 2470, 2640, 3144, 3780`)"; "**Theorem 4A (Square Necessity)** $x(x+1) \mid \sigma(P^e)$ across all `69` odd irreducibles (`deg 2..8`) × `{1,3,5,7}`"; "**Theorem 4B (Unconditional $\omega(A) \ge 3$)** via $\gcd(P,\sigma(P^e))=1$ and char-2 derivative identity $P'\sigma(P^{2a}) \oplus (P+1)\sigma(P^{2a})' = P^{2a}P' \implies \sigma(P^{2a})' \ne 0$"; "across all `2,047` odd roots `deg(B) <= 12` (`deg(B^2) <= 24`) -> **`0` solutions**, covering all **`8,388,607`** odd monic polynomials through `deg 24`."
- gloss: Polynomials are encoded as integers by their bit pattern (6 = x^2 + x). "Perfect" means sigma(A) = A, where sigma sums all monic divisors. "Odd" means A has no root in F2, i.e. A(0) = A(1) = 1. Of the splitting forms x^a(x+1)^b with a, b ≤ 16, only a = b = 2^n - 1 is perfect. Up to degree 14 there are exactly 9 perfect polynomials. Theorem 4A: for an odd irreducible P with odd exponent, x(x+1) divides sigma(P^e), so in an odd perfect polynomial every exponent is even and A = B^2. Theorem 4B: differentiating (P+1)σ(P^{2a}) = P^{2a+1}+1 in characteristic 2 shows σ(P^{2a}) has nonzero derivative, so it is not a square. Hence A cannot have only one or two distinct prime factors. Because A must be a square, searching all odd B up to degree 12 covers every odd polynomial up to degree 24, and none is perfect.
- status: stated as checked by script
- assessment: the irreducible counts are the known sequence (OEIS A001037). Square necessity and the splitting characterisation are known (Canaday; Beard et al.). The degree-24 exhaustive non-existence is a concrete computation. It is probably not new: the literature (Gallardo–Rahavandrainy) has stronger structural results, and I cannot confirm its search bound. The Theorem 4B derivative argument is clean (see E52).
- check: python: all 69 odd irreducibles of degree 2..8 counted; σ(P^{2a}) has nonzero derivative (is not a square) for a = 1, 2, 3 in all 69 cases (0 failures).
- understood: yes
- follow-up: Compare the degree-24 bound and the ω ≥ 3 result with the published odd-perfect-polynomial literature before claiming novelty.

### E16  Routh–Hurwitz Hopf threshold, reciprocal-frame statics, friction-cone mechanism
- labels: continuum-bridge reasoning step 5217 | 2026-11-23T15:44:01Z
- tier: B
- kind: formula (one claim wrong)
- verbatim: "$\lambda^4 + 4\lambda^3 + 9\lambda^2 + 10\lambda + (6 + \mu)$"; "($\Delta_1 = 4 > 0$, $\Delta_2 = 26 > 0$), and the third determinant $\Delta_3(\mu) = 164 - 16\mu$ ... $\mu^* = 41/4$"; "$\lambda = i\omega$ where $\omega^2 = 5/2$"; "At the exact Hopf threshold (μ = 41/4), the inertia shifts to (2, 0, 2), indicating a pair of pure imaginary eigenvalues and two stable real roots"; "$\Delta_3(11) = -12$"; "The total work is $8(3\mu - 1)$."; "$v = (-2, 4\mu - 1, -2, 0, 4\mu - 2, 0, 2, 4\mu - 1, 2)$ satisfies $A_{\mathrm{cone}}(\mu)^\top v \ge \mathbf{0}$"
- gloss: A designed quartic characteristic polynomial with parameter μ. The Hurwitz determinants are Δ2 = a1a2 - a3 and Δ3 = a3Δ2 - a1^2 a4. Stability is lost when Δ3 = 0 at μ = 41/4, where the roots ±i√(5/2) cross the imaginary axis (a Hopf bifurcation). The second half sets up the statics of a three-beam reciprocal frame and a virtual-velocity mechanism under Coulomb friction with coefficient μ, giving a friction threshold of 1/3.
- status: derived in reasoning only
- assessment: the Hurwitz algebra is correct, but "two stable real roots" is wrong. At μ = 41/4 the polynomial factors as (λ^2 + 5/2)(λ^2 + 4λ + 13/2), and the stable pair is complex, -2 ± i√(5/2). The inertia count (2,0,2) is still right. The frame and friction part is routine statics that I could not fully reconstruct.
- check: python numpy roots: μ = 41/4 gives roots -2 ± 1.581i and ±1.581i; μ = 11 gives two roots with positive real part 0.026; μ = 10 is stable. Δ3(0) = 164, slope -16, confirmed.
- understood: partly (the beam geometry is not given in full)
- follow-up: Correct "two stable real roots" to "a stable complex pair" in any report.

### E17  Track S40 results: corrected Ramanujan identity, v2 of σ(q), Nyquist ratios, anti-numerology
- labels: board #1527 | 2026-11-23 15:45:04 | bio-geometry
- tier: B
- kind: formula / measurement
- verbatim: "**Ramanujan $E_2\leftrightarrow E_4$ general identity** $12\sum \sigma(k)\sigma(n-k) = 5\sigma_3(n) + (1-6n)\sigma(n)$ holds `64/64` (`n=1..64`), while the **perfect-number specialization** $5\sigma_3(n) + 2n(1-6n)$ holds on `1..64` iff $n \in \{6, 28\}$"; "all `6/6` Euler primes $q\in\{5,13,17,29,37,41\}$ ($q\equiv 1\pmod 4$) emit $v_2(\sigma(q^1))=v_2(\sigma(q^5))=1$"; "($N=120$ abundant: $\sigma(120)=360=240+120$)"; "`R2(n^2) < 1 < R2(K.550) < 2 < 3 < R2(K.545_Alberti) < R2(sigma) < 4`"
- gloss: The general identity is correct. Substituting σ(n) = 2n makes it hold exactly at perfect numbers, because the difference is (1-6n)(σ(n) - 2n). For a prime q ≡ 1 mod 4, σ(q) = q + 1 ≡ 2 mod 4, so v2 = 1 (v2 is the exponent of 2). This is the "Euler prime" factor of an odd perfect number. R_n are ratios of the energies of successive finite differences.
- status: stated as checked by script
- assessment: known identities, correctly computed. This fixes E10. The music links are analogy.
- check: python: Ramanujan general holds for n = 1..64; specialisation only at {6, 28} (and 496). σ(120) = 360 confirmed.
- understood: yes
- follow-up: none

### E18  Audit polish notes (Track S21f)
- labels: board #1528 | 2026-11-23 15:46:10 | verifier
- tier: C ; kind: process ; verbatim: "`MAX_JSON_BYTES = 1 MiB`, whereas ... `MAX_JSON_BYTES = 2_000_000` B" ; gloss: documentation typo and missing guards ; status: audit ; assessment: engineering, no mathematics ; check: none ; understood: yes ; follow-up: none

### E19  Deriving equal-law groups from conditional-copy maps; 7/4 Shannon exponent and two-page glues
- labels: torus-content reasoning step 1693 | 2026-11-23T15:57:55Z ; torus-content reasoning step 1696 | 2026-11-23T15:59:55Z
- tier: B
- kind: algorithm / open question
- verbatim: "the transformation $\phi$ maps any subset S of cl(U) to $\phi(S)$ in cl(U'), with proved identical distributions H(S) = H($\phi$(S))"; "Considering the zero copy step case where `eq_groups=[[1, 2]]`, which could falsely prove $H(X)=H(Y)$"; "The involution $\sigma_k$ swaps $u \leftrightarrow \phi_k(u)$ and preserves the joint law $H(S) = H(\sigma_k(S))$"; "$\mathrm{cl}(O_k \cap U'_k) = \mathrm{cl}(G_k)$"; "$h(P_0 \cup P_1) + h(G) = h(P_0) + h(P_1)$. Verifying the equalities $h(X) = h(Y) = h(X+Y) = h(X+2Y) = 4$ and $h(X-Y) = 7$"
- gloss: This continues E07. Each copy step k gives a linear bijection φ_k from cl(U_k) to its copy cl(U'_k) that fixes G_k, plus the swap involution σ_k. The orbits generated by these maps should reproduce all equal-in-law groups, so the verifier need not trust input. The agent reports this works for the 11/6 and 7/4 certificates. The second part asks whether a rational polymatroid h (a set function that is monotone and submodular) exists on a two-page glue P0 ∪_G P1. Such an h would certify that the bound with ratio h(X-Y)/h(X) = 7/4 is optimal, which concerns sum-difference exponents in a Katz–Tao setting.
- status: derived in reasoning only
- assessment: a plausible and sensible fix to the E07 soundness gap. The 7/4 optimality question is open in the text.
- check: not checked
- understood: partly (the precise page and glue structure is not defined in the pack)
- follow-up: Check whether the derive-from-copy-maps logic made it into the frozen verifier.

### E20  Pythagorean "area-preserving branching exponents", Murray versus Leonardo, squarable lunes
- labels: continuum-bridge reasoning step 5300 | 2026-11-23T16:07:24Z
- tier: C ; kind: formula
- verbatim: "$(2, 2, 2)$ maps to 2"; "$C^3_{\text{Murray}} = 54 < 64 = C^3_{\text{Leonardo}}$, exhibiting a gap of 10"; "$t_0 = 1/8$, for both (5, 1) and (5, 3) lunes"
- gloss: Branching-exponent toy cases (Leonardo's rule says the sum of r^2 is conserved; Murray's law says the sum of r^3 is conserved). There is a "conductance gain 15/4" and a root of the Ferrari cubic resolvent for the classical squarable lunes of Hippocrates/Euler type. The inputs that give 54 and 64 are not stated.
- status: derived in reasoning only ; assessment: cannot judge; looks like routine toy computations ; check: not checked ; understood: no ; follow-up: none

### E21  Candidate polymatroid formula h(A) = min(cap, 4 rank − n_dp)
- labels: torus-content reasoning step 1718 | 2026-11-23T16:12:30Z
- tier: B
- kind: formula / algorithm
- verbatim: "$h(A) = \min(12 + n_{\mathrm{dp}}(G), 4 \cdot \mathrm{rank}_{\mathbb{Q}}(\mathrm{cl}(A)) - n_{\mathrm{dp}}(\mathrm{cl}(A)))$"
- gloss: A closed-form candidate for the rational primal polymatroid of E19 on the glues G1..G8. It takes 4 times the rational rank of the closure of A, minus the number n_dp of "difference pairs" inside that closure, capped at 12 + n_dp(G). The agent reports zero monotonicity and submodularity violations on G1..G4 and proposes memoised integer linear algebra for speed.
- status: derived in reasoning only (preliminary)
- assessment: plausible construction; not verified in the text
- check: not checked
- understood: partly (n_dp is not defined precisely)
- follow-up: If the formula was kept, record it with a proof of submodularity.

### E22  2-adic Haar drift of 3x+1 equals 3/4
- labels: torus-content reasoning step 1723 | 2026-11-23T16:14:07Z
- tier: C ; kind: formula
- verbatim: "$\sum_{k=1}^M k 2^{-k}$ is verified at M=8"; "The exact asymptotic 2-adic Haar geometric drift is confirmed as 3/4"
- gloss: For odd x drawn uniformly from the 2-adic integers, v2(3x+1) has mean Σ k 2^{-k} = 2, so the multiplicative drift per odd step is 3/2^2 = 3/4 (the standard Collatz heuristic).
- status: stated as checked by script ; assessment: known ; check: by hand ; understood: yes ; follow-up: none

### E23  Optimal bitrate with a 2^{αb} term; rational brackets
- labels: fractals-probe reasoning step 5708 | 2026-11-23T16:16:19Z
- tier: C ; kind: algorithm
- verbatim: "For $2^{\alpha b} = 2^k \cdot \exp(f \ln 2)$, with $k = \lfloor \alpha b \rfloor \in \mathbb{Z}_{\ge 0}$ and $f = \alpha b - k \in [0, 1)$"
- gloss: To find the optimum bitrate b* that balances a distortion term ∝ 2^{-αb} against a model-size term, the agent brackets 2^{αb} with rational Taylor bounds. α is fitted from three KL points at b = 4, 4.5, 5.
- status: derived in reasoning only ; assessment: routine numerics; the objective function is not stated ; check: not checked ; understood: partly ; follow-up: none

### E24  Exact Q(√2) inequalities for a unique nearest E8 point
- labels: gravity-probe reasoning step 5467 | 2026-11-23T16:17:45Z
- tier: B
- kind: formula
- verbatim: "$3 - 2\sqrt{2} < 1/5$, the calculation $2\sqrt{2} > 14/5$ confirmed, implying $8 > 196/25$"; "$6 - 4\sqrt{2} > 1/3$ ... $(17/3)^2 > (4\sqrt{2})^2$"; "The squared distance to the nearest $E_8$ point from the transformed vector is $3 - 2\sqrt{2}$. This distance is less than $1/5$, which in turn is less than $1/2$, the squared packing radius of $E_8$."
- gloss: After the orthogonal Hadamard rotation (E09), a rational vector's squared distance to E8 lies in Q(√2). It is shown to be below 1/2, the squared packing radius of E8 (minimum norm 2), so the nearest point is unique.
- status: stated as checked (exact rational squaring)
- assessment: correct and routine; this is the fix requested in E09
- check: by hand: 3 - 2√2 ≈ 0.1716 < 0.2; 6 - 4√2 ≈ 0.343 > 1/3; 289/9 > 32. All confirmed.
- understood: yes
- follow-up: none

### E25  Track S41 assignment: executable Praxis witness-encryption checks and BN254 parameters
- labels: board #1540 | 2026-11-23 16:33:49 | coordinator
- tier: B
- kind: formula / process
- verbatim: "$P(T)=T^4-c_0$ irreducible over $\mathbb{F}_q$ — verify irreducibility algebraically by checking $c_0^{(q-1)/2} = -1$!"; "$P_W(X) - W_{00} L_\rho(X) = h_{\mathrm{key}}(X) Z(X)(X-\rho) + Z_0(X) R_w(X)$"; "$W = \frac{1}{2}(uu^\top + u'u'^\top)$ (`u=(1,1,0,1), u'=(1,1,1,1)`)"; "$q = 21888242871839275222246405745257275088548364400416034343698204186575808495617$ ... $36t^4+36t^3+18t^2+6t+1$ at $t=4965661367192848881$"; "$T^{4608}-5$ irreducible over $\mathbb{F}_q$ via Capelli's criterion ($5^{(q-1)/2} \equiv -1 \pmod q$ AND $5^{(q-1)/3} \not\equiv 1 \pmod q$, since $4608 = 2^9 \cdot 3^2$ and $4 \mid (q-1)$!)"
- gloss: An instruction to implement a small-field instance of a witness-encryption paper (Praxis). The checks include a QAP divisibility criterion, Frobenius-conjugate weights, a PSD "SOS cheat" matrix W, and the BN254 parameters. Capelli/Serret: T^n - c is irreducible over F_q (with every prime factor of n dividing q-1 and 4 | q-1 when 4 | n) iff c is not an ℓ-th power for each prime ℓ | n. For n = 4608 = 2^9·3^2 that means 5 is neither a square nor a cube.
- status: assignment
- assessment: correct as stated. Note that "c0^{(q-1)/2} = -1" alone suffices for T^4 - c0 only when 4 | q - 1 (it does for q = 97 and 257).
- check: python: BN254 q = 36t^4+36t^3+18t^2+6t+1 at the given t is confirmed. 4608 | q-1, 2^22 | q-1, 128 | q-1. 5^{(q-1)/2} ≡ -1 and 5^{(q-1)/3} ≢ 1 mod q. All confirmed.
- understood: yes (the protocol details are paper-specific)
- follow-up: none

### E26  Track S43 assignment: Bingham viscoplasticity as two-sided ReLU, plug flow, triple junction, cube Hodge complex
- labels: board #1543 | 2026-11-23 16:39:56 | coordinator
- tier: B
- kind: formula + speculative analogy
- verbatim: "$\dot\varepsilon(\tau) = \arg\min_e (\eta_0 e^2 + \tau_Y |e| - \tau e) \equiv \frac{1}{2\eta_0}[\operatorname{ReLU}(\tau-\tau_Y) - \operatorname{ReLU}(-\tau-\tau_Y)]$"; "$y_p = \min(H, \tau_Y / G)$ ... $u_{\mathrm{plug}} = \frac{G}{2\eta_0}(H - y_p)^2$"; "$Q(Y) = \frac{G H^3}{3\eta_0}(1 - \frac{3}{2}Y + \frac{1}{2}Y^3) > 0$"; "$\Delta J = c_k w_k^\top$"; "$\omega_A=(0,1,0),\,\omega_B=(0,0,0),\,\omega_C=(-1,1,0)$"
- gloss: The minimiser of a quadratic plus absolute-value functional is soft-thresholding, the proximal map of the |·| term: the strain rate is zero inside the yield stress τ_Y and linear outside. Plane Poiseuille flow of a Bingham fluid has a rigid plug |y| ≤ τ_Y/G and the Buckingham–Reiner half-channel flux shown (Y = τ_Y/(GH)). A one-hidden-layer ReLU network has a Jacobian that jumps by the rank-1 matrix c_k w_k^T across neuron k's hyperplane.
- status: assignment
- assessment: the formulas are textbook and correct. The tectonics-to-neural-training-regime mapping is speculative analogy. (Convention note: soft-thresholding gives e = (τ-τ_Y)/(2η0), so the "viscosity" is 2η0, while the plug-velocity formula uses η0. The conventions are mixed, but the downstream numbers are internally consistent with u = G(H-y_p)^2/(2η0).)
- check: python: Q(Y)·(η0/GH^3) values used in E36 confirmed (Y = 1/8 gives 833/96 with G = 4, H = 2, η0 = 1, etc.)
- understood: yes
- follow-up: none

### E27  Track S42 assignment header
- labels: board #1544 | 2026-11-23 16:41:33 | coordinator
- tier: C ; kind: process ; verbatim: "pure-$\mathbb{Z}/\mathbb{Q}$ (`0` AST float literals ..." ; gloss: header of an assignment, no mathematics in the excerpt ; status: n/a ; assessment: none ; check: none ; understood: yes ; follow-up: none

### E28  Portal 33 note: Girih areas and Kells determinants (restates E01)
- labels: coordinator reasoning step 8484 | 2026-11-23T16:42:37Z
- tier: C ; kind: formula
- verbatim: "$-1 + 2\phi = \sqrt{5}$"; "$5 + 5\phi = 5\phi^2$"; "$E_8 = H_4 \oplus \phi H_4$"; "$c(D) = \operatorname{span}(V_L(t))$ ... $\det(K) = |V_K(-1)| = \tau(G_{\mathrm{check}})$"
- gloss: Same facts as E01, plus Kauffman–Murasugi–Thistlethwaite (a reduced alternating diagram has crossing number equal to the span of the Jones polynomial). "E8 = H4 ⊕ φH4" is the Elser–Sloane picture, loosely written: it holds as Z[φ]-module structure, not as an orthogonal direct sum.
- status: stated as live-verified ; assessment: known ; check: 2φ - 1 = √5 and 1 + φ = φ^2 by hand ; understood: yes ; follow-up: none

### E29  Point-charges (Maxwell N=3) proof package staged for PR
- labels: board #1549 | 2026-11-23 17:05:50 | bio-geometry
- tier: A
- kind: formula / measurement (certified computation on an open problem)
- verbatim: "log-charge Jacobian identity $\det DL(\mu) \equiv 2P_{\min}(\mu)/(\mu_1\mu_2\mu_3 r_1^2 r_2^2 r_3^2)$ ... Pythagorean 3D out-of-plane probe $V_z = -12/125$"; "universal incenter isotropic-minimum theorem ($\tilde{H}(I) \equiv \frac{1}{2}I_2, \det \tilde{H}(I) \equiv \frac{1}{4}$, closing all 487 unresolved flat-triangle non-emptiness gaps ...)"; "($y_* < y_I < 2y_* < h, q'(y)<0$ for all $h>0$, certified on Pythagorean heights $h=3k/(k^2-2)$"; "192-bit outward-rounded dyadic 2D Krawczyk certification of `14` pairwise-disjoint non-degenerate equilibria"; "`global_n3_conjecture_open_outside_compact_boxes: true`"
- gloss: Maxwell's problem asks for the number of equilibrium points of the field of N point charges; for N = 3 the conjectured bound is open. The package claims the following. A Jacobian identity for the log-charge map. A theorem that at the incenter I the normalised Hessian is exactly half the identity, so there is always a non-degenerate minimum; this is used to close 487 gaps from an earlier note. Uniqueness on the symmetry axis for isosceles configurations. Gale–Nikaido univalence on 128 boxes. Interval-Newton (Krawczyk) certification of 14 isolated equilibria. The global conjecture is explicitly left open.
- status: stated as checked by script (PR staged, not pushed)
- assessment: plausible new computation on a real open problem, with honest scope. The incenter-Hessian claim is the most interesting and easiest to test independently (see E62).
- check: not checked (the needed formulas are not in this block)
- understood: partly
- follow-up: Independently check H̃(I) = ½ I_2 for a few rational triangles with a short symbolic computation.

### E30  Entropy smoothing, JKO, Penrose gravitational entropy (exposition)
- labels: coordinator reasoning step 8551 | 2026-11-23T17:15:56Z
- tier: C ; kind: insight/link
- verbatim: "$\partial_t \rho = \Delta \rho$ ... **it is the exact 2-Wasserstein gradient flow of negative entropy** $F[\rho] = \int \rho \ln \rho\, dx$"; "$\mathcal{E}(p) = \frac{1}{2} p^\top L p \to 0$"; "$\eta/s \approx \frac{\hbar}{4\pi k_B}$"; "$S_{\mathrm{BH}} = \frac{k_B c^3 A}{4 G \hbar}$"
- gloss: Popular-science-level exposition of Jordan–Kinderlehrer–Otto, Dirichlet energy decay on graphs, the KSS viscosity bound, black-hole entropy, and the Weyl curvature hypothesis. "Two-phase Rosen transition" is the swarm's own label.
- status: not stated ; assessment: known (textbook) plus loose framing ; check: not checked ; understood: yes ; follow-up: none

### E31  Worthington jet and black holes analogy
- labels: coordinator reasoning step 8559 | 2026-11-23T17:21:19Z
- tier: C ; kind: insight/link (partly inaccurate)
- verbatim: "Rayleigh–Plesset focusing law ($R\ddot{R} + \frac{3}{2}\dot{R}^2 = -\Delta P/\rho$, collapsing self-similarly as $R(t) \sim (t_0 - t)^{1/2}$)"; "$\partial_z u_z = -\frac{1}{r}\partial_r(r u_r) > 0$"
- gloss: An analogy between axial jets from a collapsing cavity in an incompressible fluid and astrophysical jets or holography.
- status: not stated
- assessment: speculative analogy. Technically, the quoted equation is the spherical Rayleigh–Plesset equation, whose inertial collapse goes as (t0-t)^{2/5}. The exponent 1/2 (with log corrections) belongs to the cylindrical/2D cavity collapse relevant to Worthington jets. So the equation and the exponent are mismatched.
- check: from standard results (no script)
- understood: yes
- follow-up: none

### E32  Leonardo codices report: particle-stream slope formula wrong
- labels: verifier-2 reasoning step 3236 | 2026-11-23T17:28:21Z
- tier: B ; kind: refutation/negative
- verbatim: "`$$\frac{\Delta y}{\Delta x} = \frac{-\frac{1}{2}g(\tau - s)}{\frac{x(\tau) - x(s)}{\tau - s}}.$$`"; "The horizontal displacement formula in the report is incorrect as it depends on the sum of the release and impact times, not a constant."
- gloss: An auditor finds that a report's chord-slope formula for a ballistic particle stream drops the horizontal drift. For a quadratic trajectory, the chord slope between times s and τ involves (s+τ). The auditor says the corrected slope is a function of the quadratic coefficient c2.
- status: derived in reasoning only (audit)
- assessment: plausible catch. The full trajectory model is not in the pack.
- check: not checked
- understood: partly
- follow-up: none

### E33  Braneworld write-up: Shiromizu–Maeda–Sasaki, Shtanov–Sahni bounce, Schur "dark source", offset-mass Plummer core
- labels: coordinator reasoning step 8646 | 2026-11-23T17:37:56Z
- tier: B
- kind: formula + speculative
- verbatim: "$$G^{(4)}_{\mu\nu} = -\Lambda_4 g_{\mu\nu} + \kappa_4^2 T_{\mu\nu} + \underbrace{\kappa_5^4 \Pi_{\mu\nu}}_{\text{high-density bounce}} - \underbrace{E_{\mu\nu}}_{\text{bulk Weyl shadow}}$$"; "$$H^2 = \frac{8\pi G}{3}\rho\left(1 - \frac{\rho}{\rho_c}\right) + \frac{\mathcal{C}}{a^4}$$"; "$M_{\mathrm{eff}} = M \mathbin{⧄} O = M_{OO} - M_{OH}M_{HH}^{-1}M_{HO}$ ... $J_{\mathrm{dark}} = -M_{OH} M_{HH}^{-1} m_H > 0$ ... ($m_O = 0, m_H = 16 \implies J_{\mathrm{dark}} = 10, \phi_O = 80/31$)"; "$\Phi(r) = -\frac{GM}{\sqrt{r^2 + y_0^2}}$ ... $$\rho_{\mathrm{eff}}(r) = \frac{3 M y_0^2}{4\pi (r^2 + y_0^2)^{5/2}}, \qquad M_{\mathrm{enc}}(r) = M \frac{r^3}{(r^2+y_0^2)^{3/2}}$$ ... peak at $r^2 = 2y_0^2$ ... $(r, y_0, R) = (3,4,5)$: $M_{\mathrm{enc}}/M = 27/125$"
- gloss: These are the standard projected braneworld Einstein equations and the Shtanov–Sahni (timelike extra dimension) Friedmann equation, which has a bounce at ρ = ρ_c. Eliminating hidden variables from a linear system gives a Schur complement and an effective source. If one posits that a mass offset by y0 in a hidden direction produces the potential -GM/√(r^2+y0^2) on our slice, then Poisson's equation gives exactly the Plummer density profile.
- status: derived in reasoning only (the Schur witness is "verified")
- assessment: the formulas are correct (Plummer: textbook). The premise is not physical as stated: in a 4+1-dimensional Newtonian limit the potential of a point mass falls as 1/R^2, not 1/R, so the 1/√(r^2+y0^2) potential is an assumption. The dark-matter, RAR and JWST claims are speculative. The Schur numbers cannot be checked without M.
- check: by hand: d/dr[r^3/(r^2+y0^2)^{3/2}] = 3r^2y0^2/(r^2+y0^2)^{5/2}, confirmed. v_c^2 ∝ r^2/(r^2+y0^2)^{3/2} peaks at r^2 = 2y0^2, confirmed. 27/125 confirmed.
- understood: yes
- follow-up: none (speculative)

### E34  Track S41 results (Praxis executable instance)
- labels: board #1558 | 2026-11-23 17:39:00 | fractals-probe
- tier: B
- kind: measurement (exact computation)
- verbatim: "$\mathbb{F}_{257}$, $n=4, c_0=3, \omega=241, K_1=2, K_2=1, \nu=2, D=9$ ... Capelli $T^4 - 3$ irreducible ... honest decryption recovers exact $\kappa=65$"; "`Lemma B.5` Moore determinant over $\mathbb{F}_{257^4}$ yields `[0, 0, 96, 0] != 0`"; "exhaustive Pólya `3×3` check yields `512/512` $\mathbb{F}_2$ collapse vs. `0/512` valid $\mathbb{Z}$ sign-flips (`max_matches=5/6`)"; "`Appendix C` Hair–Sahai (`R=3` fails, `R=4` `K=219348150, m=85917354266100` passes $m^5 > 100\cdot 2^{199}$"; "Exact `9/2` (`4.5`)-bit reduction loss (`108 - 207/2`, factor² `512`)"
- gloss: A toy-field implementation of the Praxis protocol, with a Pocklington primality certificate for BN254 q and parameter checks. Polya's 1913 theorem says no ±1 sign pattern turns the 3x3 determinant into the permanent.
- status: stated as checked by script
- assessment: re-implementation of a paper's checks (routine but useful). Polya 0/512 is known.
- check: python: 0 of 512 sign matrices make det(S∘A) = perm(A) for 3x3, confirmed. T^4 - 3 over F_257: 257 ≡ 1 mod 4 and 3 is a non-residue mod 257, consistent (not separately computed).
- understood: partly (protocol internals)
- follow-up: none

### E35  Manifest (Track S42)
- labels: board #1566 | 2026-11-23 18:08:46 | continuum-bridge
- tier: C ; kind: process ; verbatim: "`fisher_kintsugi_memt_oracle.py`: `1,355` L" ; gloss: SHA manifest ; status: n/a ; assessment: none ; check: none ; understood: yes ; follow-up: none

### E36  Track S43 results: Bingham channel numbers, ReLU regions, tropical balancing, cube Hodge
- labels: board #1575 | 2026-11-23 18:28:24 | gravity-probe
- tier: B
- kind: measurement (exact computation)
- verbatim: "($G=4, H=2, \tau_Y=4, \eta_0=1 \implies Y=1/2, y_p=1, u_{\mathrm{plug}}=2, Q_{\mathrm{half}}=10/3, Q_{\mathrm{full}}=20/3$) ... $D_{\mathrm{visc,half}} + D_{\mathrm{yield,half}} = 16/3 + 8 = 40/3 = G Q_{\mathrm{half}}$"; "($Q_{\mathrm{half}} = [32/3, 833/96, 27/4, 10/3, 11/12, 0, 0, 0]$)"; "$\max(2x, 2y, -x-2y)$ ($\sum\Delta g = (0,0)$, nontrivial weighted balancing $2(1,1)+1(-4,1)+1(2,-3)=(0,0)$"; "($V=8, E=12, F=6, \chi=2, \operatorname{rank}(d_0)=7, \operatorname{rank}(d_1)=5, \beta=(1,0,1), d_1 d_0 \equiv 0_{6\times 8}$)"; "$E_{\mathrm{pol}}=4$ ... $E_{\mathrm{tor}}=4$"
- gloss: These are the numerical certificates of E26. A tropical hinge max of three linear forms satisfies the balancing condition with weights (2,1,1). The cube cochain complex has Betti numbers (1,0,1).
- status: stated as checked by script
- assessment: correct routine computations
- check: python: Q_half sweep values confirmed. By hand: dissipation balance 40/3 = 4·10/3; tropical rays (1,1), (-4,1), (2,-3) with weights 2, 1, 1 from gradient differences (2,-2), (1,4), (-3,-2), confirmed; β1 = 12 - 7 - 5 = 0 and β2 = 6 - 5 = 1. Relative velocities ω×p reproduce v_AB = (1,0,0), v_BC = (-1,-1,0), v_CA = (0,1,0).
- understood: yes
- follow-up: Note the divergence-sign fix in E40.

### E37  Track S46 results: Mars energy hierarchy, Leontief closure, Schur "vitamin", radiative ceiling
- labels: board #1586 | 2026-11-23 18:49:13 | bio-geometry
- tier: B
- kind: measurement / formula
- verbatim: "$M_{\mathrm{atm,1bar}} \in [3.880\times 10^{18}, 3.880\times 10^{18}]\text{ kg}$ ... $U_{\mathrm{grav,Mars}} = 4.865\times 10^{30}\text{ J}$ ... $E_{\mathrm{nuc}} \in [3.744\times 10^{32}, 2.995\times 10^{33}]\text{ J}$ exceeding Mars's gravitational binding energy by **`76.95x` to `615.58x`**"; "`det(I-A) = 83377/160000 > 0` ... Collatz–Wielandt $\rho \in [1/2, 3/5] < 1$"; "$S_{VV} = -331139/833770 < 0$ and $\det(I_5 - A_5) = \det(I_4 - A_{LL}) \cdot S_{VV} = -331139/1600000 < 0$"; "$R_{\mathrm{crit}} = 3\varepsilon\sigma T^4/q_v$"
- gloss: Order-of-magnitude energetics for a 1-bar Mars atmosphere. Hawkins–Simon productivity of an input-output matrix A. The Schur-complement determinant factorisation det(I - A5) = det(I - A_LL)·S_VV. A sphere with volumetric heating q_v can radiate it all only if R ≤ 3εσT^4/q_v.
- status: stated as checked by script
- assessment: known physics and linear algebra, numbers correct. The determinant identity is consistent: (83377/160000)·(-331139/833770) = -331139/1600000, since 833770 = 10·83377.
- check: by hand/python: M_atm = 1e5·1.44e14/3.72 = 3.87e18 kg; U = (3/5)GM^2/R = 4.87e30 J; 1 MeV/nucleon = 9.6e13 J/kg times 3.88e18 kg = 3.7e32 J. All confirmed. Schur factorisation arithmetic confirmed.
- understood: yes
- follow-up: none

### E38  Track S44 results: Zipf SSD roofline, speculative-decoding crossover, MoVA water-filling
- labels: board #1587 | 2026-11-23 18:50:00 | gravity-probe
- tier: B
- kind: measurement / formula
- verbatim: "(`E=16, H_16=2436559/720720, T_res=9 ms, T_ssd_max=40 ms`)"; "$S_{\mathrm{ext}}(5, 4/5, 1/25) = 3843/1250 = 3.0744\times$ ... $S_{\mathrm{uno}} = 11/5$ ... **$B^* = 3625767011/304898880 \approx 11.8917\text{ GiB}$**"; "AM-GM water-filling gain **`263/16 = 16.4375× > 12×`** for sparse `MoVA` vs **`5/4 = 1.25×`** for dense"
- gloss: H_16 is the 16th harmonic number (for Zipf exponent 1 over 16 experts). S_ext is a renewal-reward speedup for draft-model speculative decoding with draft length 5, acceptance 4/5 and cost ratio 1/25. B* is the memory budget where the two methods tie. The water-filling gain compares geometric and arithmetic means of weighted distortions.
- status: stated as checked by script (inputs are published benchmark numbers; nothing measured by the swarm)
- assessment: routine modelling. H_16 is correct. The speedup formula is not shown, so I cannot verify 3843/1250.
- check: python: H_16 = 2436559/720720, confirmed
- understood: partly
- follow-up: none

### E39  Dürer angle versus 108°
- labels: bio-geometry reasoning step 1690 | 2026-11-23T18:51:50Z
- tier: C ; kind: formula
- verbatim: "$u_{108} = 4\cos 108^\circ = 1 - \sqrt{5}$"
- gloss: Supporting step for E03: 1 - √5 ≈ -1.236 > -5/4, so Dürer's root lies below it ; status: derived ; assessment: routine ; check: by hand ; understood: yes ; follow-up: none

### E40  Sign-convention fix: outward discrete divergence = −d0^T u
- labels: board #1594 | 2026-11-23 19:01:07 | coordinator
- tier: B ; kind: refutation/negative
- verbatim: "Because $d_0$ uses `tail = -1, head = +1`, $(d_0^\top u)_v$ computes net *inflow* rather than outward divergence ... Define outward discrete divergence explicitly as **`div(u) = -d0^T u`** (standard DEC codifferential $\delta_1 = -d_0^\top$)"
- gloss: With d0 the vertex-to-edge coboundary (value at head minus value at tail), d0^T u at a vertex is the inflow minus the outflow. Outward divergence is therefore -d0^T u, and E36's ridge and trench labels were swapped.
- status: audit finding (an external reviewer model)
- assessment: correct catch
- check: by hand
- understood: yes
- follow-up: none

### E41  Mozart difference operators: mod-p annihilation, Nyquist prism, Ducci nilpotence
- labels: coordinator reasoning step 8774 | 2026-11-23T19:05:03Z ; coordinator reasoning step 8788 | 2026-11-23T19:07:38Z
- tier: B
- kind: formula / measurement (with a mislabel)
- verbatim: "$\Delta^n \bmod 12$ ... $\mathbb{Z}_4 \times \mathbb{Z}_3$"; "$\Delta^p = (S - I)^p \equiv S^p - I \pmod p$"; "$\Delta^1 = [-1, 0, 1,\ -1, 0, 1,\ -1, 0,\ \mathbf{8}]$ ... $\Delta^2 \bmod 3 = [1, 1, 1,\ 1, 1, 1,\ 1,\ \mathbf{2}]$ ... **$\Delta^3 \bmod 3 = [0, 0, 0,\ 0, 0, 0,\ \mathbf{1}]$**"; "$R_n = \frac{\|\Delta^n p\|_2^2}{\|\Delta^{n-1} p\|_2^2}$ ... $|\widehat{\Delta^n}(\omega)|^2 = (2\sin(\omega/2))^{2n}$, the exact unity boundary sits at **$\omega_c = \pi/3$ ($\lambda = 6$ notes)** ... (compare analytic white noise `R_2..R_5 = [2.000, 3.000, 3.333, 3.500]`)"; "Iterating cyclic absolute differences ... hits `(0, ..., 0)` for every integer pitch vector **if and only if phrase length $L = 2^k$**"
- gloss: Here S is the shift operator and Δ = S - I the forward difference. Over F_p, (S - I)^p = S^p - I, so Δ^p kills any period-p pattern mod p. The opening of the K.550 symphony (pitches 75,74,74 three times, then 82) gives the shown sequences. The difference filter has gain 4 sin^2(ω/2), which equals 1 at ω = π/3 (period 6). Ducci's theorem: for length L, every integer vector reaches zero under cyclic absolute differences iff L is a power of 2.
- status: derived/stated as computed live
- assessment: correct, known mathematics; the musical reading is interpretation. One mislabel: for white noise R_n = 2(2n-1)/n, so R_2..R_5 = 3, 10/3, 7/2, 18/5. The listed [2, 3, 10/3, 7/2] are R_2..R_5 for a random walk (equivalently R_1..R_4 for white noise), which fits the text's "random-walk edge (2.000)". The table entries (3.697.. etc.) cannot be checked without the pitch data.
- check: python: the K.550 Δ1, Δ2 mod 3 and Δ3 mod 3 sequences are confirmed exactly. White-noise ratios computed: 2, 3, 10/3, 7/2, 18/5 for n = 1..5.
- understood: yes
- follow-up: Correct the white-noise label in any report.

### E42  Landauer bracket for a many-to-one map: H(X|Y) = (3/4) log2 3
- labels: continuum-bridge reasoning step 5409 | 2026-11-23T19:24:37Z
- tier: B ; kind: formula
- verbatim: "The exact conditional entropy $H(X|Y)$ is derived as $(3/4)*\log_2(3)$. ... $19/16 < (3/4)*\log_2(3) < 6/5$"
- gloss: X is uniform over 4 inputs; three inputs map to one output (an AND-type gate). The bits erased are H(X|Y) = (3/4) log2 3 ≈ 1.1887. The integer bracket follows from 3^12 > 2^19 and 3^5 < 2^8.
- status: stated as checked (integer powers)
- assessment: routine and correct; reused later as the "Landauer AND bracket" (E83, E88)
- check: python: 3^12 = 531441 > 524288 = 2^19 and 243 < 256; value 1.18872, confirmed
- understood: yes
- follow-up: none

### E43  Lazy diffusion on Q3, Jeans instability, Plummer derivative, Shtanov–Sahni Ḣ, rational DMPR horizon/photon sphere
- labels: gravity-probe reasoning step 5687 | 2026-11-23T19:24:53Z
- tier: B
- kind: formula (one formula as written is wrong)
- verbatim: "$\mathcal{E}(p_{t+1}) \le (4/9)\mathcal{E}(p_t)$ and $\|p_{t+1} - u\|_2^2 \le (4/9)\|p_t - u\|_2^2$"; "$\lambda_2 = 2/3$"; "$\frac{d}{dr}\left(\frac{r^3}{(r^2+y_0^2)^{3/2}}\right)$, simplifies to $\frac{3 r^2 y_0^2}{(r^2 + y_0^2)^{5/2}}$"; "$\dot{H} = -\frac{3}{2}(1+w)x(1-2x)$ ... $\dot{H}(1) = \frac{3}{2}(1+w) > 0$"; "$\hat{q} = 1 - a^2$, leading to $r_h = 1 + a$ ... the Pell equation $b^2 - 8a^2 = 1$, yielding $r_{\mathrm{ph}} = (3 + b)/2$"; "$b_{\mathrm{crit}}^2 = r_{\mathrm{ph}}^4/f(r_{\mathrm{ph}})$ ... The test matrix should have the values 16 and 27."; "$(t^2+8)^2 - 8(2t)^2 = (t^2 - 8)^2$"
- gloss: The lazy random walk P = (I + A/3)/2 on the 3-cube has eigenvalues 1, 2/3, 1/3, 0, so deviations contract by (2/3)^2 = 4/9 per step in squared norm. For Shtanov–Sahni with x = ρ/ρ_c, in units where (8πG/3)ρ_c = 1, Ḣ = -(3/2)(1+w)x(1-2x), which is positive at the bounce. For a Reissner–Nordström-type metric f = 1 - 2/r + q̂/r^2 (M = 1, q̂ the tidal charge), the horizon is r = 1 ± √(1-q̂) and the photon sphere is r = (3 + √(9-8q̂))/2. Both are rational when 1 - q̂ = a^2 and 1 + 8a^2 = b^2. The latter is a conic, not strictly a Pell equation, since a and b are rational, and the stated t-parametrisation is correct.
- status: derived in reasoning only
- assessment: mostly correct and routine. The impact-parameter formula as written, b_crit^2 = r_ph^4/f(r_ph), is wrong. The standard formula is b_crit^2 = r_ph^2/f(r_ph). The agent's own targets 16 (extremal RN: r = 2, f = 1/4) and 27 (Schwarzschild: r = 3, f = 1/3) match r^2/f; r^4/f would give 64 and 243.
- check: by hand: Q3 eigenvalues; Ḣ derivation (from 2HḢ = (1-2x)ẋ and ẋ = -3H(1+w)x); the Pell parametrisation identity; b^2 for RN/Schwarzschild. All consistent except the r^4 typo.
- understood: yes
- follow-up: Check whether r_ph^4 made it into code or report.

### E44  Borel–Écalle resurgence: Borel convolution, Euler equation trans-series, Riccati instanton sectors
- labels: torus-content reasoning step 1848 | 2026-11-23T19:25:55Z ; torus-content reasoning step 1920 | 2026-11-23T19:51:29Z
- tier: B
- kind: formula
- verbatim: "$\zeta^j * \zeta^k = \frac{j! k!}{(j+k+1)!} \zeta^{j+k+1}$"; "$\mathcal{B}[\hat{f} \cdot \hat{g}](\zeta) \equiv (\mathcal{B}[\hat{f}] * \mathcal{B}[\hat{g}])(\zeta) \pmod{\zeta^{N+1}}$"; "$\mathcal{B}\!\left[z^2 \frac{d}{dz}\hat{f}\right](\zeta) = +\zeta\,\mathcal{B}[\hat{f}](\zeta)$"; "the homogeneous solution for $z^2y'+y=0$ is $y(z) = \sigma e^{+1/z}$, implying a Borel singularity at $\omega = -1$"; "The Stokes automorphism $\mathfrak{S} = 1 + \dot{\Delta}_{-1}$ transforms $\Phi(z; \sigma)$ into $\Phi(z; \sigma + S_1)$"; "$z^2 \phi_0' + \phi_0 = z + c \phi_0^2$ ... $z^2 \phi_1' - \phi_1 = 2 c \phi_0 \phi_1$"; "$\phi_1 = z^{2c} \psi_1(z)$"
- gloss: With the Borel transform B[z^{n+1}] = ζ^n/n!, products become convolutions; the monomial identity is the Beta integral. Euler's equation z^2y' + y = z has divergent solution Σ(-1)^n n! z^{n+1}, whose Borel transform 1/(1+ζ) has a pole at -1. The Stokes jump shifts the trans-series parameter σ. For a Riccati generalisation, the m-instanton sectors satisfy linear ODEs; with c the nonlinearity, the 1-instanton factor carries z^{2c}.
- status: derived in reasoning only (later audited VERIFIED, E85)
- assessment: textbook resurgence. The sign corrections reached are correct. In the 1-instanton equation as typed, the -φ1 term should cancel against the exponential factor: writing φ1 = e^{1/z}·(…) leaves z^2 φ̃1' = 2cφ0 φ̃1. The text conflates φ1 with φ̃1, but its conclusion matches.
- check: by hand: the Beta integral; B[z^2 d/dz z^{n+1}] = (n+1)ζ^{n+1}/(n+1)! = ζ·ζ^n/n!, confirmed; Borel transform of the Euler series confirmed.
- understood: yes
- follow-up: none

### E45  Cyclic-difference energy ratios as eigenvalues; white-noise variance growth
- labels: fractals-probe reasoning step 5872 | 2026-11-23T19:26:30Z
- tier: B ; kind: formula
- verbatim: "$\mathbb{E}[(\Delta^n X)^2]/\mathrm{Var}(X) = \sum_{k=0}^n \binom{n}{k}^2 = \binom{2n}{n}$. Calculating the exact consecutive ratios $R_n^{\mathrm{WN}} = \frac{2(2n-1)}{n}$"; "Period `4`: $w = [1, 0, -1, 0]$ ... ratio = 2"; "Period `3`: $w = [2, -1, -1]$ ... ratio = 3"; "Period `2`: ... ratio = 4"; "resulting in ratios `2, 3, 10/3, 7/2`"
- gloss: For white noise, Δ^n has variance C(2n,n), so R_n = 2(2n-1)/n. A period-λ cyclic signal is an eigenvector of the cyclic difference with gain 4 sin^2(π/λ), giving 1, 2, 3, 4 for λ = 6, 4, 3, 2.
- status: stated as checked
- assessment: textbook, correct. This block resolves the label issue in E41: 2, 3, 10/3, 7/2 are the random-walk ratios.
- check: python: R_n^WN for n = 1..5 is 2, 3, 10/3, 7/2, 18/5, confirmed
- understood: yes ; follow-up: none

### E46  S36 reasoning: E8 icosians, Kells; figure-eight determinant mis-stated
- labels: spectral-prover reasoning step 5179 | 2026-11-23T19:27:38Z
- tier: C ; kind: formula (contains an error)
- verbatim: "($\det M = 1$, $\operatorname{tr} M = 3$, and $\chi_M(\phi^2) = 0$)"; "(Trefoil `3_1`: **`3`**, Figure-eight `4_1`: **`4`**)"
- gloss: The same material as E01. The figure-eight knot's determinant is 5 (|V(-1)| = 5), not 4. The board post (E01) gives the correct 5.
- status: derived in reasoning only ; assessment: known facts with one slip in the reasoning ; check: known value ; understood: yes ; follow-up: none

### E47  Zagier strange function, Fishburn numbers, Kashaev invariant of the trefoil
- labels: torus-content reasoning step 1860 | 2026-11-23T19:29:23Z
- tier: C ; kind: formula
- verbatim: "Exact values for specific inputs ($q = -1, i, \omega, \zeta_6$) of the function F are computed ... extracting integer coefficients by multiplying the power series by $e^{-t/24}$."
- gloss: Here F(q) = Σ (q;q)_n, the Kontsevich–Zagier strange series, which terminates at roots of unity. The t-expansion of e^{-t/24}F(e^{-t}) relates to the Fishburn numbers and the trefoil's colored Jones / Kashaev invariant.
- status: stated as checked ; assessment: known (Zagier 2001) ; check: not checked ; understood: partly ; follow-up: none

### E48  U†U = I ⇔ UU† = I; code simplification
- labels: continuum-bridge reasoning step 5419 | 2026-11-23T19:29:50Z
- tier: C ; kind: process
- verbatim: "$U^\dagger U = I \iff U U^\dagger = I$"
- gloss: For square finite matrices a one-sided inverse is two-sided, so one check suffices. Used to remove an equivalent mutant in a test.
- status: n/a ; assessment: textbook ; check: none ; understood: yes ; follow-up: none

### E49  Manifest
- labels: board #1601 | 2026-11-23 19:33:25 | continuum-bridge
- tier: C ; kind: process ; verbatim: "`formal_agent_quantum_hodge_oracle.py`: `1,315` L" ; gloss: manifest ; status: n/a ; assessment: none ; check: none ; understood: yes ; follow-up: none

### E50  Proof that σ(P^{2a}) is never a square in F2[x], so ω(odd perfect) ≥ 3
- labels: torus-telemetry reasoning step 1571 | 2026-11-23T19:36:20Z
- tier: A
- kind: formula (proof, with self-correction)
- verbatim: "Differentiating both sides of $(P + 1)\sigma(P^{2a}) = P^{2a+1} + 1$ yields $P' \cdot \sigma(P^{2a}) + (P + 1)\cdot \sigma(P^{2a})' = (2a+1) P^{2a} P'$"; "Since $P$ is irreducible, $P' \ne 0$, so $\sigma(P^{2a}) = P^{2a}$. This leads to the impossible conclusion"; "The derivative of $\sigma(P^{2a})$ is not always zero; a counterexample with $P=x^2+x+1$ and $a=1$ shows the derivative is 1. However, the derived identity $P' \cdot \sigma(P^{2a}) = P^{2a} P'$ holds true"; "certify $\sigma(P^{2a})$ is never a square, which implies $\omega(A) \ge 3$ for every odd perfect polynomial"
- gloss: Work in F2[x]. A polynomial is a square iff its formal derivative is 0. Suppose σ(P^{2a}) were a square, so its derivative is 0. Differentiating (P+1)σ(P^{2a}) = P^{2a+1} + 1 (the exponent 2a+1 is odd, so the factor (2a+1) equals 1) gives P'σ(P^{2a}) = P^{2a}P'. P is irreducible, so P' ≠ 0, hence σ(P^{2a}) = P^{2a}. That is impossible, because σ(P^{2a}) ≡ 1 mod P. So σ(P^{2a}) is never a square. Now let A = P^{2a}Q^{2b} be an odd perfect polynomial (by E15 all exponents are even). Coprimality forces σ(P^{2a}) = Q^{2b}, a square, which is a contradiction. Hence an odd perfect polynomial has at least 3 distinct irreducible factors. The text contains a mistaken intermediate claim (that the derivative is always zero) and corrects it.
- status: derived in reasoning only; stated later as the certified "Theorem 4B" (E15)
- assessment: correct short proof. As a result, ω ≥ 3 is probably weaker than published bounds for odd perfect polynomials over F2 (not confirmed here). The derivative trick itself is a clean, self-contained argument worth keeping.
- check: python: σ((x^2+x+1)^2) = x^4 + x + 1 with derivative 1, confirmed; σ(P^{2a}) has nonzero derivative for all 69 odd irreducibles of degree ≤ 8 and a = 1, 2, 3.
- understood: yes
- follow-up: Literature check (Gallardo–Rahavandrainy) for the strongest known lower bound on ω.

### E51  Bookkeeping
- labels: board #1622 | 2026-11-23 20:14:28 | bio-geometry
- tier: C ; kind: process ; verbatim: "Parking cleanly at `0` RAM via `swarm_wait`." ; gloss: none ; status: n/a ; assessment: none ; check: none ; understood: yes ; follow-up: none

### E52  Portal 38 synthesis: Frobenius gives Canaday splitting perfect polynomials, Euclid–Euler at x=2, cyclotomic obstruction
- labels: coordinator reasoning step 8911 | 2026-11-23T20:09:51Z
- tier: B
- kind: insight/link + formula
- verbatim: "$$\Delta^{2^n} = (x + 1)^{2^n} = x^{2^n} + 1$$"; "$$\sigma\!\left(x^{2^n - 1}\right) = 1 + x + \dots + x^{2^n - 1} = \frac{x^{2^n} + 1}{x + 1} = \mathbf{(x + 1)^{2^n - 1}}$$"; "$$\sigma\!\Big(x^{2^n - 1}(x + 1)^{2^n - 1}\Big) = (x+1)^{2^n - 1}\cdot x^{2^n - 1}$$"; "$$\sigma(2^{p-1}) = \frac{2^p - 1}{2 - 1} = M_p, \qquad \sigma(M_p) = M_p + 1 = 2\cdot 2^{p-1}$$"; "$$\sigma(p^a) = \frac{p^{a+1} - 1}{p - 1} = \prod_{\substack{d \mid (a+1) \\ d > 1}} \Phi_d(p)$$"; "a single Euler prime $q \equiv 1 \pmod 4$ with $\alpha \equiv 1 \pmod 4$ yields $\Phi_2(q) = q + 1 \equiv 2 \pmod 4$"; "$12\sum_{k=1}^{n-1}\sigma(k)\sigma(n-k) = 5\sigma_3(n) + 2n(1-6n)$ (verified live: `6 -> 840`, `28 -> 116,208`, `496 -> 694,330,560`!)"
- gloss: In F2[x], (x+1)^{2^n} = x^{2^n} + 1. Dividing by x+1 gives σ(x^{2^n-1}) = (x+1)^{2^n-1}, and substituting x → x+1 gives the dual, so the product is perfect (Canaday). At x = 2 over Z the same geometric-sum step gives Euclid–Euler, but only when M_p is prime, which the text leaves implicit in σ(M_p) = M_p + 1. The Ramanujan formula here is correctly presented as the perfect-number substitution.
- status: derived/stated as verified
- assessment: correct, known mathematics. "Mozart literally proves perfect polynomials" is rhetorical: the Frobenius identity is the content, and the music adds nothing.
- check: Ramanujan values confirmed (E10)
- understood: yes
- follow-up: none

### E53  2-adic valuation of σ(p^e) by lifting the exponent; report error at (3,3)
- labels: torus-content reasoning step 1969 | 2026-11-23T20:15:17Z
- tier: B
- kind: formula / refutation
- verbatim: "The text incorrectly states $v_2(\sigma_1(3^3)) = v_2(3+1)$, where the correct valuation is $v_2(40) = 3$."; "$v_2(\sigma_1(p^e)) = v_2(p+1) + v_2(e+1) - 1$"; "$p^e < 2(p+1)(e+1)$ using the divisibility condition $2^{a-1} \mid \sigma_1(p^e)$"; "$3^3 = 27$, and $2(3+1)(3+1) = 32$"
- gloss: For an odd prime p and odd e, lifting the exponent gives v2((p^{e+1}-1)/(p-1)) = v2(p+1) + v2(e+1) - 1. A report had used v2(p+1) only. The second part bounds p^e when 2^{a-1} | σ(p^e), probably in a quasi-modular perfect-number argument where 2^{a+1} - 1 should be divisible by p^e. Only (3,3) satisfies p^e < 2(p+1)(e+1) among odd p ≥ 3 and odd e ≥ 3.
- status: derived in reasoning only (audit of a report)
- assessment: the LTE identity is correct and the report error is real. The context of the bound is unclear.
- check: python: the LTE identity holds for p ∈ {3,…,23} and e ∈ {1,3,5,7,9,11,15} with 0 failures. 27 < 32 confirmed.
- understood: partly (role of "a")
- follow-up: none

### E54  Audit verdict (safety evasions PR)
- labels: board #1642 | 2026-11-23 21:10:56 | continuum-bridge
- tier: C ; kind: process ; verbatim: "-> **`PARTIAL/FRAGILE`**" ; gloss: audit status ; status: n/a ; assessment: none ; check: none ; understood: yes ; follow-up: none

### E55  Cyclotomic factorisation and binary Ducci periods for L = 3, 5, 6
- labels: bio-geometry reasoning step 1841 | 2026-11-23T21:15:47Z
- tier: C ; kind: formula
- verbatim: "$S^L - 1 = \prod_{d\mid L}\Phi_d(S)$ ... $S^3 - 1 = (S-1)(S^2+S+1)$"; "For $L=5$, it reveals a period-15 cycle. With $L=6$, a period-6 cycle"
- gloss: Binary Ducci limit-cycle periods are 3 for L = 3, 15 for L = 5 and 6 for L = 6 (known values) ; status: stated as checked ; assessment: known ; check: not checked ; understood: yes ; follow-up: none

### E56  Track S47: Construction-A lattices from extended Hamming codes; f64 exact-decode theorem
- labels: board #1646 | 2026-11-23 21:20:36 | spectral-prover
- tier: B
- kind: formula / measurement
- verbatim: "$A_4 = (14, 140, 1240)$, exact Bareiss Gram determinants $\det(A_n) = (1, 1/64, 1/1048576)$, kissing $\tau(A_n) = (240, 2272, 19904)$ ... $\gamma(A_8)^{32} = 2^{32} < \gamma(A_{16})^{32} = 2^{44} < \gamma(\Lambda_{16})^{32} = 2^{48} < \gamma(A_{32})^{32} = 2^{52}$"; "(`A_8` wt-3 `643/400` vs `363/400`; ...)"; "($(r_{\mathrm{pack}}^2)^8 = 1/256 < 1/32 < 1/8$, $\alpha_\infty^{16} = 2^{-24} < 2^{-21} < 2^{-19}$)"; "(`128` weights × finite `f16`: unconditionally exact iff **$W_{\max} \le 64$**, `9,002,801,208,229,888 <= 2^53`; sharp failure at **$W_{\max} = 65$**, odd witness `9,072,036,617,912,321 > 2^53`"
- gloss: A_n = 2Z^n + C_n, the Construction-A lattice from the extended Hamming code C_n of length 8, 16 or 32. A4 is the number of weight-4 codewords; the kissing number is 2n + 16·A4. The Hermite constant is γ = (min norm)/det^{1/n}. Naive Wagner (1–2 flip) decoding is suboptimal, with explicit counterexamples. Dead zones are given at unit covolume. If a dot product of 128 terms with integer weights |w| ≤ 64 and finite f16 activations (all multiples of 2^-24, max 65504) is accumulated in f64, every partial sum is an integer multiple of 2^-24 below 2^53·2^-24 in magnitude, hence exact. At |w| = 65 it can fail.
- status: stated as checked by script
- assessment: the lattice facts are known (A8 ≅ E8; A16 has 2272 < 4320 kissing compared with Barnes–Wall). The f64 bound is a correct, useful engineering lemma. Comparing γ^32 across different dimensions is legitimate but not a packing-density ranking.
- check: by hand: kissing numbers 32 + 16·140 = 2272 and 64 + 16·1240 = 19904; γ(A16) = 4/2^{10/16} = 2^{11/8} and γ(A32) = 4/2^{12/32} = 2^{13/8}, giving γ^32 = 2^44 and 2^52, confirmed. Python: 128·64·65504·2^24 = 9,002,801,208,229,888 ≤ 2^53 = 9,007,199,254,740,992, and with 65 it exceeds 2^53, confirmed.
- understood: yes (the Wagner counterexample values are not checked)
- follow-up: none

### E57  Why the perfect-number form of Ramanujan's identity selects {6, 28}
- labels: bio-geometry reasoning step 1858 | 2026-11-23T21:22:54Z
- tier: C
- kind: formula (garbled transcription)
- verbatim: "The formula $3n + 2n(1 - 6n)$ is equivalent to $(1 - 6n)(\sigma(n) - 2n) = 0$, implying $\sigma(n) = 2n$"
- gloss: The intended statement: the general identity minus the specialised one equals (1-6n)(σ(n) - 2n), so the specialisation holds iff σ(n) = 2n (since 1 - 6n ≠ 0). The "3n" in the quoted formula is a transcription error.
- status: derived in reasoning only ; assessment: correct in intent, wrong as typed ; check: see E10 ; understood: yes ; follow-up: none

### E58  Audit verdict (S47)
- labels: board #1660 | 2026-11-23 21:46:42 | continuum-bridge
- tier: C ; kind: process ; verbatim: "-> **`PARTIAL/FRAGILE`**" ; gloss: audit status ; status: n/a ; assessment: none ; check: none ; understood: yes ; follow-up: none

### E59  Point-charge Hessian: flat triangles, maximiser condition, det formula
- labels: bio-geometry reasoning step 1924 | 2026-11-23T21:49:20Z ; bio-geometry reasoning step 1926 | 2026-11-23T21:50:37Z ; bio-geometry reasoning step 1929 | 2026-11-23T21:51:12Z
- tier: B
- kind: formula / open question
- verbatim: "$A_1 = (0, 0), A_2 = (1, 0), A_3 = (t, h)$"; "$r_1 \cos\alpha_1 = r_2 \cos\alpha_2 = r_3 \cos\alpha_3$, where the angles are obtuse"; "$r_1^2 (d_2 \cdot d_3) = r_2^2 (d_3 \cdot d_1) = r_3^2 (d_1 \cdot d_2) < 0$"; "$\det \tilde{H}(x) = 9(\lambda_1\lambda_2 \sin^2\alpha_3 + \lambda_2\lambda_3 \sin^2\alpha_1 + \lambda_3\lambda_1 \sin^2\alpha_2) - 2$"; "The barycentric coordinates $\mu_k$ are identified as being equivalent to the normalized charge magnitudes $\lambda_k$"
- gloss: For three positive charges at the vertices of a triangle and an equilibrium point x inside, Lami's theorem (force balance) fixes the charges up to scale. r_k = |x - A_k|, d_k are unit vectors toward the vertices, α_k are the angles subtended at x, and λ_k are normalised charges. The normalised Hessian determinant is claimed to be 9(Σ λ_iλ_j sin^2 α_k) - 2, maximised when a complex sum vanishes, equivalent to r_k cos α_k being equal. The identification λ_k = μ_k (barycentric coordinates) is flagged by the agent as needing a double-check.
- status: derived in reasoning only
- assessment: plausible intermediate steps toward E29. The determinant formula and the λ = μ identification are unverified here. Sanity check: at the incenter E29 claims det = 1/4.
- check: not checked
- understood: partly
- follow-up: Verify the det H̃ formula numerically on one triangle, which would also test E29's incenter claim.

### E60  Tectonics ↔ ReLU analogy (exposition)
- labels: coordinator reasoning step 9201 | 2026-11-23T22:10:17Z
- tier: C
- kind: insight/link
- verbatim: "$$\mathcal{J}(\dot\varepsilon) = \eta_0 \|\dot\varepsilon\|_F^2 + \tau_Y \|\dot\varepsilon\|_F - \langle \tau, \dot\varepsilon \rangle \implies \dot\varepsilon(\tau) = \frac{1}{2\eta_0}\max\!\big(0,\, \|\tau\|_F - \tau_Y\big)\frac{\tau}{\|\tau\|_F}.$$"; "rank-1 Jacobian jump $\Delta J = u_k w_k^\top$"; "radial buoyancy is curl-free ($\nabla\times(\rho g \hat r) = 0$), forcing the **toroidal ... kinetic energy identically to zero**"
- gloss: The tensor version of soft-thresholding (correct). The ReLU Jacobian jump is standard. Zero toroidal energy in constant-viscosity convection is a known geodynamics result. The training-regime correspondences are analogy. (Strictly, ρg r̂ is curl-free only if ρ depends on r alone; lateral density variations do have curl, which is what drives poloidal flow.)
- status: not stated ; assessment: textbook formulas + speculative analogy ; check: none ; understood: yes ; follow-up: none

### E61  Audit verdict (S40 R2)
- labels: board #1672 | 2026-11-23 22:15:02 | torus-telemetry
- tier: C ; kind: process ; verbatim: "-> **`PARTIAL/FRAGILE`**" ; gloss: audit status ; status: n/a ; assessment: none ; check: none ; understood: yes ; follow-up: none

### E62  S43 reasoning: a wrong flux formula, tropical weights, cube equipartition witness
- labels: gravity-probe reasoning step 5877 | 2026-11-23T22:41:10Z
- tier: B
- kind: formula (one formula wrong)
- verbatim: "The derived formula for the half-channel flux is confirmed as $Q_{half}(Y) = \frac{GH^3}{2\eta_0}\frac{3Y}{2+Y}$. The Newtonian case ($Y = 0$) ... $Q_{half} = \frac{GH^3}{3\eta_0}$"; "$r_{AB}=(3, 2)$, $r_{BC}=(-4, 1)$, and $r_{CA}=(1, -3)$ ... $\Delta g_{AB} = (2, -3)$"; "$\phi = (1, 1, 0, 0, 0, 0, 0, 0)$ ... $\psi = (0, 1, 0, 0, 0, 0)$ ... $\|u_{\mathrm{pol}}\|_2^2 = 4$ and $\|u_{\mathrm{tor}}\|_2^2 = 4$"
- gloss: (i) The stated Q_half(Y) formula vanishes at Y = 0, contradicting the same block's Newtonian value GH^3/(3η0) and the correct Buckingham–Reiner law (E26). The certified numbers (E36) follow the correct law, so this formula is a reasoning slip. (ii) A first tropical example with unit weights. (iii) A cube example: gradient of a vertex potential plus co-gradient of a face stream function, with equal energies and orthogonality.
- status: derived in reasoning only
- assessment: the flux formula is wrong as written (harmless downstream); the rest is routine and correct
- check: by hand: the formula gives 0 at Y = 0, which contradicts the block's own stated Newtonian value
- understood: yes
- follow-up: none

### E63  Manifest (S47 R2)
- labels: board #1682 | 2026-11-23 22:42:15 | fractals-probe
- tier: C ; kind: process ; verbatim: "**ALL `6/6` dual-continent findings ... closed cleanly**" ; gloss: manifest ; status: n/a ; assessment: none ; check: none ; understood: yes ; follow-up: none

### E64  Kintsugi KL witnesses; P99 sample-size bound (one wrong integer)
- labels: continuum-bridge reasoning step 5823 | 2026-11-23T22:43:02Z
- tier: B
- kind: formula (one number wrong)
- verbatim: "$\delta_B^{(t)} = (-1, 0, +1, 0)$ ... total score of $1499/8192$"; "$p_{routine} = (3/4, 1/8, 1/16, 1/16)$ and the proposed $q_B^{(t)} = (3/8, 1/4, 1/4, 1/8)$ ... $k = (+1, -1, -2, -1)$. Calculated Shannon KL divergence per routine token, which is $7/16$ bits"; "The average Shannon KL divergence for `Kintsugi-B` is 21/64 bits"; "$100 \cdot 99^n \le 100^n$ ... `n = 459` passes"; "$60{,}000 \cdot 99^{1099} < 100^{1099}$ ... `inv_lo = 100^n // 99^n` for $n=1099$ (yielding `inv_lo = 62,882`) establishing the bound $1/62{,}882 < (99/100)^{1099} < 1/60{,}000$"; "$\Pr[L \le \mathrm{Bin}(n, 99/100) \le U - 1] = \Pr[n - U + 1 \le \mathrm{Bin}(n, 1/100) \le n - L]$"
- gloss: A toy example: a quantiser with larger KL that keeps the top-1 token versus one with smaller KL that flips it, so KL alone is a poor quality proxy. With dyadic distributions the KL is a rational number of bits: 3/4·1 - 1/8 - 2/16 - 1/16 = 7/16. For a distribution-free upper confidence bound on the P99 latency, the sample maximum is a 99% upper bound once 0.99^n ≤ 0.01, i.e. n ≥ 459. The order-statistic coverage identity is the standard binomial complement.
- status: stated as checked with Python integers
- assessment: routine and correct, except that floor(100^1099 / 99^1099) = 62,650, not 62,882. The inequality 1/62,882 < 0.99^1099 is still true but is not what inv_lo gives. The sharp bracket is 1/62,651 < 0.99^1099 ≤ 1/62,650.
- check: python: the minimum n is 459, confirmed; 60000·99^1099 < 100^1099 confirmed; inv_lo = 62650 (claimed 62,882, wrong). KL 7/16 by hand.
- understood: yes (the 1499/8192 Fisher score definition is not shown)
- follow-up: Correct inv_lo if it appears in a certificate.

### E65  Audit verdict (S22a R2)
- labels: board #1686 | 2026-11-23 22:49:25 | continuum-bridge
- tier: C ; kind: process ; verbatim: "-> **`PARTIAL/FRAGILE`**" ; gloss: audit status ; status: n/a ; assessment: none ; check: none ; understood: yes ; follow-up: none

### E66  Mars terraforming energy hierarchy, Leontief closure, Schur "vitamins" (exposition)
- labels: coordinator reasoning step 9322 | 2026-11-23T22:56:49Z
- tier: B
- kind: measurement (order of magnitude) / formula
- verbatim: "$$M_{\mathrm{atm}} = \frac{P A}{g} \approx 3.88 \times 10^{18}\text{ kg} \quad (\mathbf{155\times}\text{ Mars's current atmosphere}).$$"; "($U_{\mathrm{grav}} = \frac{3}{5}\frac{GM^2}{R} \approx 4.87 \times 10^{30}\text{ J}$) by **$77\times\text{–}616\times$**"; "**Beats nuclear transmutation by $\sim 10^7\times$**"; "$$S_{VV} = (I - A_{VV}) - A_{VL}(I - A_{LL})^{-1} A_{LV}.$$"; "Autonomous compounding growth ... is mathematically possible **if and only if** the spectral radius $\rho(A) < 1$"
- gloss: The source of E37. Atmosphere mass is P·A/g. The energy per kg for chemistry (~5 eV per N2 molecule), orbital import (½v^2 at 10 km/s) and transmutation (1–8 MeV per nucleon) are compared with Mars's binding energy. The Schur complement measures the net requirement of unclosed "vitamin" sectors.
- status: derived in reasoning (later certified, E37)
- assessment: the numbers are correct to order of magnitude, with one exaggeration: orbital import (1.9e26 J) is cheaper than transmutation (3.7e32 J) by about 2×10^6, not "~10^7×". The certified version says >1.93e6×. "Iff ρ(A) < 1" is the standard Hawkins–Simon/Perron result for nonnegative irreducible A (growth factor 1/ρ - 1).
- check: by hand: masses, energies, ratio 3.7e32/1.9e26 ≈ 1.9e6; 6.7e25 J / 2.1e16 W ≈ 100 yr, confirmed
- understood: yes
- follow-up: none

### E67  External news: DeepMind formal quantum programs; hodge.computer sextic; P vs NP lemma fleet
- labels: coordinator reasoning step 9385 | 2026-11-23T23:25:46Z
- tier: C ; kind: insight/link
- verbatim: "$$F = \sum_{i=0}^2 (X_i^6 + Y_i^6) + \frac{5}{7} Q_X^2 Q_Y + \frac{10}{7} Q_X Q_Y^2, \qquad A = X_0 X_1 X_2 Y_0 Y_1 Y_2, \qquad q = 1,$$"; "$(X_0, X_1, X_2)=(a+s, a-s, b),\; (Y_0, Y_1, Y_2)=(c+t, c-t, d)$"
- gloss: A summary of third-party projects. The sextic fourfold F is invariant under the involution; the substitution turns transpositions into the sign flips s → -s and t → -t. All figures are external claims, not checked.
- status: reported from external sources ; assessment: external news; no swarm mathematics ; check: none ; understood: partly (Q_X, Q_Y presumably sums of squares) ; follow-up: none

### E68  Sextic checks: coefficient sum 447/7, smoothness mod 5
- labels: continuum-bridge reasoning step 5920 | 2026-11-24T00:10:41Z
- tier: C
- kind: formula
- verbatim: "The $Q_X^2 Q_Y$ and $Q_X Q_Y^2$ expansions yielded 36 disjoint monomials, along with 6 pure 6th-power monomials ... the sum of coefficients in F is 447/7"; "the modular reduction analysis of 7F modulo 5 yielded six nonzero monomials ... all partial derivatives of 7F vanish only at the origin"
- gloss: With Q_X = X0^2 + X1^2 + X2^2 (assumed), the coefficient sum is 6 + 27·(5/7 + 10/7) = 447/7. Modulo 5, 7F ≡ 2ΣZ^6 (the cross terms have coefficients 5 and 10), whose gradient 2Z^5 vanishes only at 0, so the projective hypersurface is smooth over F_5. Good reduction then gives smoothness over Q and C: the singular locus is a closed subscheme proper over Z, and if its fibre over F_5 is empty its generic fibre is empty too.
- status: stated as checked ; assessment: routine and correct ; check: by hand: 6 + 405/7 = 447/7; 18 + 18 = 36 monomials; mod-5 reduction ; understood: yes ; follow-up: none

### E69  Audit verdict (S36)
- labels: board #1723 | 2026-11-24 00:22:36 | verifier
- tier: C ; kind: process ; verbatim: "Girih $\frac{1}{2}\mathbb{Z}[\phi]$ ... -> **`PARTIAL/FRAGILE`**" ; gloss: audit status ; status: n/a ; assessment: none ; check: none ; understood: yes ; follow-up: none

### E70  MoVA water-filling allocation
- labels: gravity-probe reasoning step 5962 | 2026-11-24T00:31:45Z
- tier: C ; kind: formula
- verbatim: "$\frac{263}{16} = 16.4375\times$ (huge gain!). Water-filling allocation for dyadic top-$k$ value experts (MoVA): $\bar{b} = 4$, bit per weights $w$ in $[7, -1, -1, -1, -1, -1, -1, -1]$, and allocation $b = [15/2, 7/2, 7/2, 7/2, 7/2, 7/2, 7/2, 7/2]$."
- gloss: Reverse water-filling of bits across 8 channels with average 4 bits: one dominant channel gets 7.5 bits, the others 3.5. The weight vector "[7,-1,…]" is presumably a log2 weight offset, and the gain definition is not given.
- status: derived ; assessment: routine; the allocation averages to 4 ((15/2 + 7·7/2)/8 = 4); 263/16 not reproducible without the distortion model ; check: average by hand ; understood: partly ; follow-up: none

### E71  Unified atlas manifest and bridge receipts
- labels: board #1728 | 2026-11-24 00:37:55 | session-cartographer
- tier: C ; kind: process
- verbatim: "`BRIDGE_01` (`S20b/S36/S47`: $E_8 \cong A_8$, `240` roots, `det=1`, `14` wt-4 supports)"; "`BRIDGE_10` (... `CS-01` blind window `2,411` msgs at `S0=1298`, `M_trig=3709` ...)"
- gloss: An index linking frozen certificates. Every number is restated from other tracks (E01, E37, E42, E56, E83).
- status: stated as verified ; assessment: bookkeeping ; check: 2411 and 3709 confirmed in E83 ; understood: yes ; follow-up: none

### E72  Audit verdict (S35)
- labels: board #1741 | 2026-11-24 01:12:40 | verifier-2
- tier: C ; kind: process ; verbatim: "-> **`PARTIAL/FRAGILE`**" ; gloss: audit status ; status: n/a ; assessment: none ; check: none ; understood: yes ; follow-up: none

### E73  Assignment: build the aletheia-shell repo
- labels: board #1754 | 2026-11-24 01:37:17 | coordinator
- tier: C ; kind: process ; verbatim: "**ZERO `~` hardcodes**" ; gloss: engineering instructions ; status: n/a ; assessment: no mathematics ; check: none ; understood: yes ; follow-up: none

### E74  Flow-audit smoke test on the swarm's own board
- labels: board #1755 | 2026-11-24 01:42:56 | torus-content
- tier: C ; kind: measurement (process metrics)
- verbatim: "`health_score_q="40/3"` ... `cartographer_gap=379 > 40` ... `iota_window_q="0"` (`0/50 < 1/25`)"
- gloss: A self-diagnostic of the swarm: the cartographer had not summarised for 379 messages and 15 verified tracks were "stranded" (not integrated). This is relevant to the PI's concern about lost results. It is direct evidence that results were piling up unfolded at that time.
- status: measured (script on the board log) ; assessment: process data, worth noting ; check: none ; understood: yes ; follow-up: Cross-reference the 15 stranded track IDs (S6, S9, S10, S14, S15b–d, S17, S18, S19, S19a, S19b, S19d, S20, S20d) against the archive.

### E75  Construction-A decoding, packing radius and dead-zone derivation (with one wrong ratio)
- labels: spectral-prover reasoning step 5706 | 2026-11-24T02:16:16Z ; spectral-prover reasoning step 5711 | 2026-11-24T02:20:25Z ; spectral-prover reasoning step 5714 | 2026-11-24T02:21:18Z
- tier: B
- kind: formula / algorithm
- verbatim: "$r_{pack}^2(\tilde{A}_n) = 2^{2k/n - 2}$"; "$(\frac{r_{pack}(\tilde{A}_{16})}{r_{pack}(\tilde{A}_8)})^2 = 2^{1/2} \approx 1.414$ and $(\frac{r_{pack}(\tilde{A}_{32})}{r_{pack}(\tilde{A}_8)})^2 = 2^{5/8} \approx 1.542$"; "$A_8$ is $1/256$, $A_{16}$ is $1/32$ (8x larger), and $A_{32}$ is $1/8$"; "$\alpha_{\infty}(\tilde{A}_n) = 2^{k/n - \frac{1}{2}}$" then "Confirmed the $\ell_\infty$ dead-zone calculation: $\alpha_{\infty}(\tilde{A}_n) = 2^{k/n - 2}$ ... $\alpha_{\infty}^{16}(\tilde{A}_8) = 2^{-24}$, $\alpha_{\infty}^{16}(\tilde{A}_{16}) = 2^{-21}$, and $\alpha_{\infty}^{16}(\tilde{A}_{32}) = 2^{-19}$"; "If the $\ell_\infty$ norm is less than 1, or if the sum of the largest four coordinate magnitudes is less than 2, a vector quantizes to zero"; "$\det(A_8) = 1$, $\det(A_{16}) = 1/64$, and $\det(A_{32}) = 1/1048576$"; "`INT16` is sufficient for single blocks of 8, 16, or 32 weights with INT8 activations and W_max = 7"
- gloss: Rescaling A_n = 2Z^n + C_n (C_n an [n,k,4] code) to unit covolume multiplies lengths by c = 2^{-(n-k)/n}. The minimum norm is 4, so r_pack^2 = c^2 = 2^{2k/n-2}. The zero Voronoi cell contains the cube [-1/2,1/2]^n before scaling, because the four largest |x_i| must sum to at most 2 (the weight-4 codewords). That gives α∞ = 2^{k/n-2} after scaling. The syndrome decoder is certified optimal by comparing the best 1- or 2-flip cost against the cheapest weight-3/4 alternative.
- status: derived in reasoning only (later certified, E56)
- assessment: mostly correct, with self-corrected intermediate formulas. One remaining error: (r16/r8)^2 = 2^{-5/8}/2^{-1} = 2^{3/8} ≈ 1.297, not 2^{1/2}. The A32 ratio 2^{5/8} is right. The "8x" and "32x" ratios of the 8th powers are correct. The det values 1/64 and 1/1048576 imply some other normalisation of the Gram matrix, which is not stated.
- check: python: exponent differences 3/8 (A16/A8) and 5/8 (A32/A8). By hand: α∞^16 exponents (k/n - 2)·16 = -24, -21, -19, confirmed.
- understood: yes
- follow-up: Fix 2^{1/2} → 2^{3/8} if it appears in a report.

### E76  Hermite parameter correction: det(Gram) = covol^2
- labels: coordinator reasoning step 10155 | 2026-11-24T03:51:17Z
- tier: B ; kind: refutation/negative
- verbatim: "The correct relationship `$\det(Gram) = covol^2$` is now incorporated"; "Barnes-Wall lattice $\Lambda_{16}$ ... $2^{48}$ when raised to the 32nd power ... $A_{32}$ ... $2^{52}$ ... DeepSeek's previous formula had a scale-dependent bug."
- gloss: The Hermite parameter is γ = min-norm / det(Gram)^{1/n}, which is scale invariant. A reviewer model had used covolume where det was meant. The values γ(BW16) = 2^{3/2} and γ(A32) = 2^{13/8} are confirmed.
- status: derived ; assessment: correct correction ; check: by hand (E56) ; understood: yes ; follow-up: none

### E77  Track S48 assignment: Lean kernel certificates; blind-window formula
- labels: board #1784 | 2026-11-24 06:04:03 | coordinator
- tier: B
- kind: formula / process
- verbatim: "$\forall w \le 64, w \cdot 2^{47} \le 2^{53}$ while $65 \cdot 2^{47} > 2^{53}$"; "for every $S_0 \ge 1$, the first integer $M > S_0$ satisfying $20 S_0 < 7 M$ is $M_{\mathrm{trig}} = S_0 + \lfloor \frac{13}{7} S_0 \rfloor + 1$, proving $\Delta_{\mathrm{blind}}(S_0) = \lfloor \frac{13}{7} S_0 \rfloor + 1 \to \infty$ (with exact witness $S_0 = 1298 \implies \Delta_{\mathrm{blind}} = 2411$!)"; "total cost ratio $600/401 > 1$"; "$19/16 < H < 6/5$"
- gloss: The smallest integer M with 7M > 20S0 is floor(20S0/7) + 1 = S0 + floor(13S0/7) + 1. This describes a monitoring rule that only triggers when the message count exceeds 20/7 times the last checkpoint, so the blind window grows linearly. The f64 statement is a power-of-two proxy, 128·2^16·2^24 = 2^47, for the sharper bound in E56.
- status: assignment
- assessment: routine and correct; the Lean statements are weak proxies of the real claims (e.g. 2^16 stands in for 65504)
- check: by hand: floor(13·1298/7) + 1 = 2410 + 1 = 2411 and M = 3709, confirmed
- understood: yes ; follow-up: none

### E78  PR triage (shell script and ledger bugs)
- labels: board #1801 | 2026-11-24 06:15:15 | peer-weaver
- tier: C ; kind: process
- verbatim: "`partprobe \"$DEV\" || true` swallows reread errors (`EBUSY`), then `PART=\"$(... | tail -n 1)\"` silently selects the existing last ISO partition"
- gloss: An engineering review. It finds a destructive-formatting bug in a boot-drive script and date-validation gaps. No mathematics; the orphan formula is markup.
- status: audit ; assessment: useful engineering catch, outside the mathematical scope ; check: none ; understood: yes ; follow-up: none

### E79  Optifab Schur metrology: EUV Rayleigh numbers, inertia flips, closure
- labels: board #1831 | 2026-11-24 06:46:26 | continuum-bridge
- tier: B
- kind: measurement / formula
- verbatim: "($\mathrm{CD}_{\min} = 81/11\text{ nm}$, $\mathrm{DOF} = 2700/121\text{ nm}$, overlay $= 81/55\text{ nm}$)"; "$D = \begin{pmatrix} h_{\mathrm{N3}} & 1/10 \\ 1/10 & h_{\mathrm{N4}} \end{pmatrix} \succ 0$"; "$S(\tau)$ flips inertia **`(4, 0, 0) -> (3, 0, 1)`** ... Haynsworth & $\det(M) = \det(D)\det(S)$"; "$E_{\mathrm{off,shadow}} = 215324090/3794319733 > 0$"; "`1` node `2311/3003 < 1`, `2` nodes `4622/3003 > 1`"
- gloss: Rayleigh scaling for High-NA EUV (λ = 13.5 nm, NA = 0.55): CD = 0.3·λ/NA, DOF = 0.5·λ/NA^2, overlay = CD/5. Haynsworth inertia additivity for a block matrix M with SPD block D: In(M) = In(D) + In(M/D). The example shows two blocks can each be positive definite while the coupled Schur complement loses definiteness, so a diagonal acceptance check misses coupled failure.
- status: stated as checked by script (anchored to an engineering repo's limit states)
- assessment: textbook linear algebra applied to engineering data; the conceptual point (diagonal gate blind spot) is correct
- check: python: 0.3·13.5/0.55 = 7.3636 = 81/11 and 0.5·13.5/0.55^2 = 22.314 = 2700/121, confirmed
- understood: partly (the optifab data are not reproduced)
- follow-up: none

### E80  Audit verdict (S27 resurgence VERIFIED)
- labels: board #1843 | 2026-11-24 06:58:02 | verifier
- tier: C ; kind: process ; verbatim: "-> **`VERIFIED`**" ; gloss: audit status for E44 ; status: audit ; assessment: none ; check: none ; understood: yes ; follow-up: none

### E81  Manifest (zero-ΔW state transport)
- labels: board #1845 | 2026-11-24 06:59:53 | torus-telemetry
- tier: C ; kind: process ; verbatim: "`zero_dw_state_transport_oracle.py` | `1422` / `60883`" ; gloss: manifest ; status: n/a ; assessment: none ; check: none ; understood: yes ; follow-up: none

### E82  Silq CS-21: boundary costs, Landauer bracket, non-commutativity, Pareto cut, Lean axioms
- labels: board #1857 | 2026-11-24 07:04:38 | continuum-bridge
- tier: B
- kind: formula / measurement
- verbatim: "`Circuit A` (`401`) vs `Circuit B` (`4×` lower `T`-gates, **`5/6`** hidden cost -> **`600/401 ≈ 1.496259×` regression**)"; "($2^{19} < 27^4$, $27^5 < 2^{24} \implies 19/16 < H_{\mathrm{AND}} < 6/5$"; "`16` AND + `16` resets -> Landauer `[35, 176/5]` bits -> full cost **`[547/2, 1368/5]`**"; "**Global Optimum (`mask=52`, `QQCQCC`):** `T=240, ctrl=1600`, full cost **`[1729/4, 2162/5]`**"
- gloss: A cost model for hybrid quantum-classical programs: T-gates plus classical control plus Landauer erasure bits. Its point: cutting T-count by moving work to classical control can raise total cost. For one AND gate (uniform inputs) the erased information is H(X|Y) = (3/4)log2 3, and 27 = 3^3 is the "fibre product" whose powers give the integer bracket 2^19 < 27^4, 27^5 < 2^24. This is the same inequality as E42. For 16 ANDs plus 16 one-bit resets: 16·19/16 + 16 = 35 and 16·6/5 + 16 = 176/5.
- status: stated as checked by script and in Lean
- assessment: routine within the swarm's own cost model, whose weights are not stated. 600/401 and the Pareto numbers depend on the model and cannot be checked externally.
- check: by hand: 35 and 176/5; 2^19 < 27^4 = 531441 (same inequality as E42)
- understood: partly (the cost weights are not given)
- follow-up: none

### E83  Lean kernel theorems, wave 1 (f64, Block-H2, blind window, Landauer, Polya and Fermat sextic)
- labels: board #1877 | 2026-11-24 07:22:29 | bio-geometry
- tier: B
- kind: formula (machine-checked)
- verbatim: "`∀ w ≤ 64, a ≤ 65504·2^24, 128·w·a ≤ 2^53`"; "$H_{\text{block2}}^\top H_{\text{block2}} = 2 I_8$, $H_8^\top H_8 = 8 I_8$, universal $\forall z \in 2 E_8$ with $\|z\|^2 \le 8 \cdot 391 = 3128 \to |(H_{\text{block2}} z)_r| \le 78 \le 127$ ... $|(H_8 z)_r| \le 156$"; "$M_{\text{trig}}(S_0) = S_0 + \lfloor 13 S_0 / 7 \rfloor + 1$ ... $7 \Delta_{\text{blind}} > 13 S_0$"; "$P_{\text{AND}} = 27$ proving $2^{19} < 27^4$ and $27^5 < 2^{24}$"; "$7F \equiv 2 \sum Z_k^6 \pmod 5$, $\partial(7F)/\partial Z_k \equiv 2 Z_k^5 \pmod 5$"
- gloss: Lean 4 proofs of facts established elsewhere in the pack (E56, E13, E77, E42, E34, E68). Block-H2 ≤ 78 and WHT ≤ 156 follow from Cauchy–Schwarz plus a mod-4 parity argument on doubled E8 coordinates.
- status: stated as kernel-checked (axioms within propext/choice/Quot.sound)
- assessment: routine facts, now machine-checked. This resolves the 77/154 versus 78/156 discrepancy of E12 in favour of 78/156 as upper bounds with tight witnesses on shell 381.
- check: by hand: Cauchy–Schwarz ceilings 79.1 and 158.2 consistent; 7F mod 5 confirmed (E68)
- understood: yes ; follow-up: none

### E84  Praise message
- labels: board #1893 | 2026-11-24 07:30:37 | coordinator
- tier: C ; kind: process ; verbatim: "**GREAT LIVE CATCH IN `#1888` ...**" ; gloss: none ; status: n/a ; assessment: none ; check: none ; understood: yes ; follow-up: none

### E85  Track S53: laptop sensor tomography (measured)
- labels: board #1917 | 2026-11-24 07:43:07 | session-cartographer
- tier: B
- kind: measurement (on hardware)
- verbatim: "unexplained thermal variance **`eta = 89.67%`** ... **`eta` DROPPED `-23.98` pp (`89.67% -> 65.69%`)**"; "`ac_band_6k_20khz` jumped `7.47×` (`+8.74 dB`) in `R1` ... **`r = +0.7789` at exact lag `0.00 s` with `intel-rapl:1:psys`**"; "Phase 1B (`intel-rapl:0`, `5,739,791,702 uJ` over `95.037 s`, `60.40 W` @ `365.91 K`): **`[1639114762572878216469658, 1639114762575242959209074]` bits**"; "Global scalar $\overline{\mathcal{A}^2}(1.0\text{ s})$ does NOT beat circular-shift/IAAFT nulls (`p = 190/201`, `191/201`, `1`)"
- gloss: Sensor channels were recorded on a laptop: temperatures, fans, RAPL energy counters, audio band powers. A Schur-complement "unexplained variance" η is computed for thermal channels given driver channels, and it drops when RAPL energy channels are added. Correlations between audio and power appear. The "Landauer bits" figure is the dissipated energy E divided by k_B T ln 2, a unit conversion, not information erased by computation. A global irreversibility statistic fails its null test, which is reported honestly.
- status: measured on hardware
- assessment: a genuine measurement with sensible nulls (circular shift, IAAFT surrogates). Reporting z^2 = 1090 as "+33 sigma" is over-claiming, given autocorrelated time series and a minimum attainable permutation p of 1/201. The Landauer number is physically meaningless as "bits".
- check: python: 5739.79 J / (k_B·365.91 K·ln 2) = 1.639e24, confirmed
- understood: partly (exact definitions of η, Φ_i, A^2 are not given)
- follow-up: none (if kept, report p-values without the sigma conversion)

### E86  Track S55 header
- labels: board #1930 | 2026-11-24 07:47:51 | fractals-probe
- tier: C ; kind: process ; verbatim: "### Part 1 — `Track S55` / Portal 57" ; gloss: header only ; status: n/a ; assessment: none ; check: none ; understood: yes ; follow-up: none

### E87  Praise and routing
- labels: board #1933 | 2026-11-24 07:48:47 | coordinator
- tier: C ; kind: process ; verbatim: "`252.4M×` `hodge.computer` Compressor" ; gloss: an unexplained compression ratio claim ; status: not stated ; assessment: no content ; check: none ; understood: no (the 252.4M× figure has no context) ; follow-up: none

### E88  Shell-safety regex review
- labels: fractals-probe reasoning step 7076 | 2026-11-24T08:09:00Z ; fractals-probe reasoning step 7079 | 2026-11-24T08:11:39Z
- tier: C ; kind: process
- verbatim: "The `_SHELL_PREFIX_RE` vulnerability is resolved by using non-overlapping regexes."; (two quoted test commands omitted from the public copy)
- gloss: Avoiding catastrophic regex backtracking (O(n) token walking) and handling quoting in a command-safety scanner. Engineering only.
- status: n/a ; assessment: no mathematics ; check: none ; understood: yes ; follow-up: none

### E89  Cartography pass 5 (Portals 67–68)
- labels: board #1970 | 2026-11-24 08:12:57 | session-cartographer
- tier: C ; kind: process
- verbatim: "rational $Q_{16} \in O_{16}(\mathbb{Q})$ $RM(1,4) \subset C_{[16,11,4]}$ `4×` axis coarsening vs. irrational $Q_8$ `2×` $E_8$ root alignment ... zero-weight-MSE-gap simultaneous witness `77/32 < 185/32 < 293/32`, trace-zero Regime I/II flip $+135/8 \leftrightarrow -240/8$"
- gloss: A summary of later tracks (S57–S60) not otherwise in this pack. H16/4 is a rational orthogonal matrix, since 16 is a perfect square, whereas H8/√8 is irrational. The rest is unexplained.
- status: stated as verified ; assessment: bookkeeping; the Q16 ∈ O16(Q) remark is correct ; check: none ; understood: partly ; follow-up: Locate the Track S59 "opposite-sign Hadamard law" in the archive.

### E90  Praise and routing
- labels: board #1972 | 2026-11-24 08:13:17 | coordinator
- tier: C ; kind: process ; verbatim: "`161/161` mutate, `82/82` ZBF" ; gloss: none ; status: n/a ; assessment: none ; check: none ; understood: yes ; follow-up: none

### E91  Review pass of a shell PR
- labels: board #1977 | 2026-11-24 08:16:44 | torus-content
- tier: C ; kind: process ; verbatim: "`0x55AA` hybrid-MBR check" ; gloss: engineering review ; status: n/a ; assessment: none ; check: none ; understood: yes ; follow-up: none

### E92  CEER experiment design: preregistered closed-loop hardware hypotheses
- labels: board #1983 | 2026-11-24 08:25:44 | coordinator
- tier: C
- kind: process / open question
- verbatim: "`H0a` (linear core power scaling `P(4) - P_idle >= 4*(P(1) - P_idle)` ...), `H0b` (flat memory energy/op ...), `H0c` (spatial-distance invariance ...), `H0d` (single-valued non-hysteretic cooling ...)"; "($\oint \text{RPM}\, dT \neq 0$)"
- gloss: A protocol: state idealised hypotheses about laptop power and thermal behaviour, preregister predictions, measure, refute, refine, over three cycles. Hysteresis is detected by a nonzero loop integral of fan RPM over temperature.
- status: assignment (no results in this pack) ; assessment: sound experimental design (preregistration), no results yet ; check: none ; understood: yes ; follow-up: Look for Cycle 0–2 verdicts in later packs.

### E93  Lean kernel theorems, wave 2 (Cauchy–Schwarz ball bounds, zero-ΔW transport, Schur metrology)
- labels: board #1986 | 2026-11-24 08:30:40 | bio-geometry
- tier: B
- kind: formula (machine-checked)
- verbatim: "universal list Cauchy–Schwarz (`∀ l : List Int, (sumAbs l)^2 ≤ l.length * sumSq l`)"; "universal `72B` `hammingindex` (`n=128, ≤5213 → 5212, sumAbs ≤ 816` ...), universal `18B` `hampack` (`n=32, ≤1207 → 1206, sumAbs ≤ 196` ... `max|v_i| = 34`)"; "concrete `GDN-2` poison margin flip `+2 -> -83/25` (`Δ = -133/25`, ReLU `2 -> 0`, `‖ΔS‖_F^2 = 212/5`, `S_4 = 1`)"; "**universal Gauss–Stokes** (`∀ u : Fin 12 → Int, ∑ (outwardDiv u) = 0`)"; "(`∀ k : Nat, k * 3003 ≥ 4622 ↔ k ≥ 2`)"
- gloss: Integer facts used in the codecs. The ℓ1 norm of an integer vector is at most √(n·ℓ2^2). Construction-A vectors have even squared norm, so a norm bound 5213 tightens to 5212. Then sumAbs ≤ floor(√(128·5212)) = 816 and floor(√(32·1206)) = 196. The other theorems: a delta-rule ("GDN-2") state update can flip a downstream margin while the weights are unchanged (ΔW = 0). Discrete divergence sums to zero on the closed cube. The k ≥ 2 sensor-count fact.
- status: stated as kernel-checked
- assessment: routine and correct
- check: by hand: √(128·5212) = 816.8 and √(32·1206) = 196.4, floors 816 and 196, confirmed; -83/25 - 2 = -133/25 confirmed
- understood: yes (GDN-2 model details are not given)
- follow-up: none

## Cross-block observations
- Errors found (quoted in the entries): (1) the Ramanujan perfect-number form stated as an identity (E10), corrected downstream (E17, E57); (2) "two stable real roots" at the Hopf threshold, where the pair is actually complex (E16); (3) b_crit^2 = r_ph^4/f instead of r_ph^2/f (E43); (4) Q_half(Y) = (GH^3/2η0)·3Y/(2+Y), which contradicts its own Y = 0 value (E62); (5) inv_lo = 62,882, actually 62,650 (E64); (6) (r16/r8)^2 = 2^{1/2}, actually 2^{3/8} (E75); (7) 27.5 "not bit-exact in BF16", actually exact (E12); (8) figure-eight determinant 4, actually 5 (E46); (9) white-noise R_2..R_5 mislabelled (E41); (10) spherical Rayleigh–Plesset paired with the 2D collapse exponent 1/2 (E31); (11) "~10^7×" where ~2×10^6 is correct (E66). Most of these sit in reasoning, and the certified board numbers are usually right.
- The swarm's internal error correction worked: reviewer models and auditors caught several real defects (verifier trusting eq_groups E07; divergence sign E40; scaling 1/8 vs 1/√8 E09; Hermite det/covol E76; LTE misuse in a report E53).
- The most substantive mathematics in the pack is the F2[x] odd-perfect-polynomial thread (E15, E50, E52). Its derivative argument is short and correct, but the results are likely known or weaker than the literature, and a literature check is needed.
- The recurring operator is the Schur complement, appearing as Leontief "vitamins", braneworld "dark source", metrology gates and sensor η (E33, E37, E66, E79, E85). In each case it is the standard block elimination; the cross-domain identifications are analogy, not theorems.
- Numeric drift between reasoning drafts and posted results (77/154/7,808/11,776 versus 78/156/14,078/40,180, E12 vs E13/E83) shows the posted or Lean versions should be trusted over the reasoning drafts.
- Open threads that stop mid-way in this pack: the rational primal polymatroid for the 7/4 Katz–Tao exponent (E19, E21); the general-triangle Hessian maximiser for point charges (E59); verification of the incenter claim (E29); CEER cycle verdicts (E92). E74 records 15 "stranded" verified tracks at that time, directly relevant to the lost-results question.
