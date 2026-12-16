# Track S142 (`EXP-Q35a` / `PREREG-W18`): Live Archaeological Inca Khipu Database Tomography & Pure-$\mathbb{Q}$ Andean/Amazonian Engineering Oracles

- **Protocol Anchor:** `PREREG-W18` (`EXP-Q35a`, locked `2026-11-26T09:58:00Z`)
- **Primary Open Archaeological Dataset:** `khipulab/open-khipu-repository` (`MIT` license, commit `4039ca51f4de661d80d0160596309c983a62a9c7`, Zenodo DOI `10.5281/zenodo.18025748`)
- **Local Primary Database Anchor:** `data/khipu.db` (`39,170,048` B, SHA-256 `607913034a0f478c5c792025d0c3cab8a9a8f05223ed6bc9c2990122a8c1c4db`, **`619`** archaeological khipus, **`612`** with digitized cords, **`54,403`** cords, **`110,677`** knots, **`37,111`** positive-value cords)
- **Execution Discipline:** CPU-only (`CUDA_VISIBLE_DEVICES=""`, `OPENBLAS_NUM_THREADS=1`, `OMP_NUM_THREADS=1`), pure Python 3 stdlib (`sqlite3` + `fractions.Fraction`, `0` external dependencies, **`0` AST float literals**, **`0` `float()` calls**, **`0` bare `assert`s**, `0` laptop energy claims)

**Claim classes.** `G1` and `G2` are `sampled`: seeded within-khipu permutation nulls (seed `20261126`, `B = 1,000`). `G3` is `exact` for the stated model inputs. **Novelty `N0`.** Summation cords in khipus are long known from the literature, so `G1` is a re-measurement, not a new mechanism.

---

## 1. Executive Scorecard (`n2_claims = 0`, Law-4 Honest Calibration)

| Gate | Scope | Verdict | Machine-Verified Result (`B = 1,000` Seeded Nulls / Pure $\mathbb{Q}$) |
| :--- | :--- | :---: | :--- |
| **`G1`** | Real archaeological khipu hierarchical tree-sum checksums (`khipu.db`) | **`CONFIRMED`** | **`3/3` primary hierarchical sum invariants pass `p_Holm = 4/1001` (`0.003996 < 0.01`, `0/1,000` null exceedances)** while the standalone-cluster negative control is cleanly null (`p_Holm = 765/1001 = 0.7642`): top-cord adjacent cluster sum **`49/165` vs `2.10` null (`23.3×`)**, pendant-cluster head sum **`95/3,258` vs `20.59` null (`4.61×`, `95` head vs `15` tail)**, parent-to-subsidiary sum **`105/2,045` vs `70.04` null (`1.50×`)**. |
| **`G2`** | Urton `S`/`Z` chirality & `R`/`V` attachment empirical null test (`khipu.db`) | **`PARTIAL`** | **Numeric value-parity (`v mod 2`) bit encoding is `FALSIFIED` across all three binary signs once knot-type (`E`/`L`/`S`) mechanical confounding is controlled** (`TWIST` `p_Holm = 477/1001 = 0.4765`, `L`-knot controlled `p_Holm = 1/1`, `R`/`V` attachment `p_Holm = 366/1001 = 0.3656`). Naive cord-level knot direction vs parity gives a **spurious `p_Holm = 5/1001`** (`+230.30` odd cords) caused by a **Simpson's paradox**: figure-eight `E` knots (value `1`, always odd) are `72.7% Z`-tied (`5,339 Z / 2,001 S`), whereas long `L` knots (units `2..9`) are `47.6% Z`-tied (`10,973 Z / 12,091 S`). Meanwhile, **within-khipu color-class clustering is `CONFIRMED` (`p_Holm <= 5/1001`) across ALL THREE features**, and `R`/`V` attachment marks summation-cord role & nonzero status (`p_Holm = 4/1001`). |
| **`G3`** | Pure-$\mathbb{Q}$ Andean hydraulic/seismic & Amazonian floodplain stand-in oracle | **`CONFIRMED`** | `0` AST floats: exact rational Belanger hydraulic-jump transition ($Fr_1^2 > 1 \to Fr_2^2 < 1$, exact head loss $(y_2-y_1)^3/(4 y_1 y_2)$ across `k = 2, 3, 4, 5` + critical boundary `k = 1 -> 0/1`), Housner dry-stone rocking contraction $r = (1 - \frac{3}{2}\sin^2\alpha)^2 \in (0, 1)$ (`machu_picchu_stout_2_3` dissipates `120/169` = `71.0%`/impact, **`9248/2197 = 4.21×`** faster than slender `1/4` column), and exact `Casarabe` vs `Upano` vs `Tree` vs `PureRing` cut survival (`S2`: `1/1 > 68/69 > 0/1`) + Sylvester $LDL^\top$ $\lambda_2$ separation (`11/8 > 3/5 > 29/50 > 2/5 > 19/50 > 6/25`). |

---

## 2. Gate `G1` — Live Archaeological Hierarchical Tree-Sum Checksums (`CONFIRMED`)

Every cord's exact integer decimal value is reconstructed directly from `SUM(knot.knot_value_type)` (`110,465` positive-valued knots across `37,111` cords). Against **`B = 1,000`** seeded within-khipu value permutations (`seed = 20261126`), Holm–Bonferroni corrected purely in $\mathbb{Q}$ (`ALPHA_HOLM = 1/100`):

| Invariant | Observed / Eligible | Khipus | Null Mean (`B=1,000`) | Enrichment | `ge / B` | Exact `p_Holm` (`Q`) | Gate (`< 1/100`) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Top-Cord == Adjacent/Overlapping Pendant Cluster Sum** | **`49 / 165`** (`29.70%`) | `14` | `2.10` (`2101/1000`) | **`23.3×`** | `0/1000` | `4/1001` (`0.0040`) | **PASS** |
| **Pendant-Cluster First-Cord Head Sum (`>= 3` nonzero)** | **`95 / 3,258`** *(tail `15`)* | `42` | `20.59` (`20591/1000`) | **`4.61×`** | `0/1000` | `4/1001` (`0.0040`) | **PASS** |
| **Parent Cord == Sum of Direct Subsidiaries (`>= 2` kids)** | **`105 / 2,045`** (`5.13%`) | `52` | `70.04` (`35021/500`) | **`1.50×`** | `0/1000` | `4/1001` (`0.0040`) | **PASS** |
| **Negative Control: Standalone `1`-Cord Cluster == Adj. Sum** | `12 / 269` (`4.46%`) | — | `14.27` (`14273/1000`) | `0.84×` | `764/1000` | `765/1001` (`0.7642`) | **NULL (Clean)** |

**Verified Primary Archaeological Witnesses in `khipu.db`:**
- **Top-Cord Sums:** `KHIPU_ID 1000037` top cord `3005715` = **`76`** (`4 + 14 + 7 + 37 + 10 + 4`); `KHIPU_ID 1000164` top cord `3016201` = **`50`** (`33 + 0 + 2 + 13 + 0 + 2`) and top cord `3016222` = **`513`** (`55 + 46 + 214 + 57 + 44 + 97`).
- **Cluster Head Sums (6.33× Head-over-Tail Directionality: `95` First vs `15` Last):** `KHIPU_ID 1000009` cord `3000827` = **`41`** (`23 + 11 + 7`); `KHIPU_ID 1000058` cord `3007285` = **`25`** (`4 + 4 + 4 + 4 + 4 + 5`); `KHIPU_ID 1000127` cord `3014113` = **`822`** (`332 + 245 + 245`).

---

## 3. Gate `G2` — Urton `S`/`Z` Chirality & `R`/`V` Attachment Null Test (`PARTIAL`)

Across `612` digitized khipus, cord ply `TWIST` is strongly khipu-clustered: `41,569` `S`-ply vs `3,402` `Z`-ply cords, with only **`32 / 612` (`5.23%`)** khipus containing both `S` and `Z` ply. All tests below permute strictly **within each khipu** (`B = 1,000` seeded shuffles, exact integer Cochran–Mantel–Haenszel numerators for binary axes and exact `lcm`-scaled rational `L1` contingency deviation for multi-class color `COLOR_CD_1`, Holm–Bonferroni corrected per physical sign family `m <= 5`):

| Sign Family | Hypothesis | Active Khipus (`n` Cords) | `Obs - Exp` | `ge / B` | Exact `p_Holm` (`Q`) | Result (`< 1/100`) |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: |
| **`cord.TWIST` (`S` vs `Z`)** | `v mod 2` numeric parity (`v > 0`) | `21` (`2,078`) | `+8.60` | `158/1000` | `477/1001` (`0.4765`) | **FALSIFIED (Null)** |
| **`cord.TWIST` (`S` vs `Z`)** | Zero vs. nonzero (`v > 0`) | `31` (`5,160`) | `+6.09` | `253/1000` | `508/1001` (`0.5075`) | **FALSIFIED (Null)** |
| **`cord.TWIST` (`S` vs `Z`)** | Magnitude `>= 100` (`v > 0`) | `9` (`846`) | `+6.61` | `52/1000` | `212/1001` (`0.2118`) | **FALSIFIED (Null)** |
| **`cord.TWIST` (`S` vs `Z`)** | Summation-cord role | `9` (`2,709`) | `+0.62` | `577/1000` | `578/1001` (`0.5774`) | **FALSIFIED (Null)** |
| **`cord.TWIST` (`S` vs `Z`)** | **Color class (`COLOR_CD_1` `L1`)** | `30` (`4,980`) | **`+89.42`** | **`0/1000`** | **`5/1001` (`0.0050`)** | **CONFIRMED** |
| **`knot.DIRECTION` (`S` vs `Z`)** | Naive pure-cord vs parity *(CONFOUNDED)* | `227` (`18,512`) | `+230.30` | `0/1000` | `5/1001` (`0.0050`) | *Simpson Confound* |
| **`knot.DIRECTION` (`S` vs `Z`)** | **`L`-knot controlled vs parity (`2..9`)** | `95` (`7,256`) | **`+3.91`** | **`759/1000`** | **`1/1` (`1.0000`)** | **FALSIFIED (Null)** |
| **`knot.DIRECTION` (`S` vs `Z`)** | Magnitude `>= 100` *(single-knot `Z` bias)* | `124` (`11,302`) | `+64.80` | `0/1000` | `5/1001` (`0.0050`) | **CONFIRMED** |
| **`knot.DIRECTION` (`S` vs `Z`)** | **Color class (`COLOR_CD_1` `L1`)** | `221` (`18,243`) | **`+450.59`** | **`0/1000`** | **`5/1001` (`0.0050`)** | **CONFIRMED** |
| **`knot.DIRECTION` (`S` vs `Z`)** | Summation-cord role | `58` (`7,869`) | `-2.56` | `564/1000` | `1/1` (`1.0000`) | **FALSIFIED (Null)** |
| **`ATTACHMENT_TYPE` (`R` vs `V`)** | `v mod 2` numeric parity (`v > 0`) | `128` (`8,545`) | `+15.55` | `365/1000` | `366/1001` (`0.3656`) | **FALSIFIED (Null)** |
| **`ATTACHMENT_TYPE` (`R` vs `V`)** | **Zero vs. nonzero (`R` enriched nonzero)** | `125` (`12,950`) | **`-93.92`** | **`0/1000`** | **`4/1001` (`0.0040`)** | **CONFIRMED** |
| **`ATTACHMENT_TYPE` (`R` vs `V`)** | **Summation-cord role (`R` enriched)** | `28` (`3,965`) | **`-15.01`** | **`0/1000`** | **`4/1001` (`0.0040`)** | **CONFIRMED** |
| **`ATTACHMENT_TYPE` (`R` vs `V`)** | **Color class (`COLOR_CD_1` `L1`)** | `143` (`13,287`) | **`+499.91`** | **`0/1000`** | **`4/1001` (`0.0040`)** | **CONFIRMED** |

**Key Empirical Takeaway (Law 2b + Law 4):** A naive cord-level test of `knot.DIRECTION` vs `v mod 2` appears highly significant (`+230.30`, `p_Holm = 5/1001`), **purely because knot tying direction depends strongly on knot geometry**: figure-eight `E` knots (`val = 1`, always odd) are `72.7% Z` (`5,339 Z / 2,001 S`), single `S` knots (`10/100/1000`, always even) are `73.6% Z` (`49,306 Z / 17,697 S`), while long `L` knots (`2..9`) are `47.6% Z` (`10,973 Z / 12,091 S`). Controlling for knot type by restricting to `L` knots (`7,256` cords across `95` khipus) collapses the parity effect to exact null (`+3.91`, `p_raw = 760/1001`, `p_Holm = 1/1`). Instead, real khipu binary signs (`TWIST`, `knot.DIRECTION`, and `R`/`V` attachment) exhibit strong **material/color-class clustering** within khipus, and Recto (`R`) vs Verso (`V`) attachment significantly marks nonzero and summation cords (`p_Holm = 4/1001`).

---

## 4. Gate `G3` — Pure-$\mathbb{Q}$ Andean Engineering & Amazonian Floodplain Networks (`CONFIRMED`)

### 4.1 Machu Picchu / Tipón Hydraulic Jump (`g = 49/5 m/s^2`, `y_1 = 1/5 m`)
For any rational conjugate depth ratio $k = y_2 / y_1 \in \mathbb{Q}_{>1}$, $Fr_1^2 = k(k+1)/2 > 1$ transitions to $Fr_2^2 = (k+1)/(2k^2) < 1$ with exact specific-force conservation $M(y_1) = M(y_2)$ and exact rational energy dissipation $\Delta E = E_1 - E_2 = (y_2 - y_1)^3 / (4 y_1 y_2) > 0$:
- `weak_jump_k2` (`k=2/1`): $Fr_1^2 = 3/1 \to Fr_2^2 = 3/8$, $\Delta E = 1/40\text{ m}$ (`1/20 = 5.0%` dissipated).
- `oscillating_jump_k3` (`k=3/1`): $Fr_1^2 = 6/1 \to Fr_2^2 = 2/9$, $\Delta E = 2/15\text{ m}$ (`1/6 = 16.7%` dissipated).
- `steady_tipon_drop_k4` (`k=4/1`): $Fr_1^2 = 10/1 \to Fr_2^2 = 5/32$, $\Delta E = 27/80\text{ m}$ (`9/32 = 28.1%` dissipated).
- `strong_stilling_basin_k5` (`k=5/1`): $Fr_1^2 = 15/1 \to Fr_2^2 = 3/25$, $\Delta E = 16/25\text{ m}$ (`32/85 = 37.6%` dissipated).
- Critical boundary (`k=1/1`): $Fr_1^2 = 1/1 \implies \Delta E = 0/1$.

### 4.2 Housner (1963) Mortarless Dry-Stone Rocking Masonry
For aspect ratio $b/h \in \mathbb{Q}$ with $0 < (b/h)^2 < 2$ (the named aspect ratios are nominal, not measured from the sites), $\sin^2\alpha = \frac{(b/h)^2}{1 + (b/h)^2} \in \mathbb{Q}$ yields exact kinetic-energy retention $r = (1 - \frac{3}{2}\sin^2\alpha)^2 \in (0, 1) \cap \mathbb{Q}$:
- `slender_column_1_4` (`b/h = 1/4`): $r = 961/1156$, per-impact dissipation $d = 195/1156$ (`16.87%`), `25` impacts to `< 1%`.
- `ashlar_medium_1_2` (`b/h = 1/2`): $r = 49/100$, $d = 51/100$ (`51.00%`), `7` impacts to `< 1%`.
- `machu_picchu_stout_2_3` (`b/h = 2/3`): $r = 49/169$, $d = 120/169$ (`71.01%`), `4` impacts to `< 1%` — **`9248/2197` (`4.21×`) faster passive dissipation per impact** than a `1/4` slender column.
- `sacsayhuaman_squat_1_1` (`b/h = 1/1`): $r = 1/16$, $d = 15/16$ (`93.75%`), `2` impacts to `< 1%` (`r^2 = 1/256`).

### 4.3 Amazonian Floodplain Causeway Stand-In Models Named After `Casarabe` (Prümers 2022) and `Upano Valley` (Rostain 2024)

The graphs below are 13- and 16-node idealized layouts (a 2-ring with 6 spokes, and a 4 by 4 grid), named after the sites; they are not networks extracted from LiDAR survey data.
Exact rational flood-cut survival fractions ($S_1, S_2, S_3$) and pure-$\mathbb{Q}$ Sylvester $LDL^\top$ algebraic connectivity brackets ($L(G) + J_n - \mu I_n \succ 0 \iff \lambda_2(G) > \mu$):

| Network Topology | `n` | `m` | $\beta_1$ | `S1` (1-Cut) | `S2` (2-Cut) | `S3` (3-Cut) | Exact $\lambda_2$ Bracket (`Q`) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **`casarabe_c2_6`** *(2-ring + 6-spoke)* | `13` | `24` | `12` | **`1/1`** | **`1/1`** (`100.0%`) | **`1009/1012`** (`99.70%`) | `(11/8, 7/5)` (`1.375..1.400`) |
| **`upano_grid_4x4`** *(4×4 rectilinear grid)* | `16` | `24` | `9` | **`1/1`** | **`68/69`** (`98.55%`) | **`240/253`** (`94.86%`) | `(29/50, 3/5)` (`0.580..0.600`) |
| **`spanning_tree_t13`** *(null single-trunk tree)* | `13` | `12` | `0` | `0/1` (`0%`) | `0/1` (`0%`) | `0/1` (`0%`) | `(19/50, 2/5)` (`0.380..0.400`) |
| **`pure_ring_c13`** *(ring without radials)* | `13` | `13` | `1` | `1/1` | `0/1` (`0%`) | `0/1` (`0%`) | `(11/50, 6/25)` (`0.220..0.240`) |

Both `Casarabe` and `Upano` match the exact `24`-causeway budget yet strictly dominate both a spanning tree (`0%` survival on every flood cut) and a pure unspoked ring (`0%` survival on every 2-cut AND strictly lower $\lambda_2 < 6/25$ than the 2-hop tree's `19/50`), while `Casarabe`'s concentric rings + radials lift $\lambda_2$ by `+1` identically above the spanning tree ($\frac{3-\sqrt{5}}{2} \to \frac{5-\sqrt{5}}{2} > 11/8$) with `100%` 2-cut and `99.70%` 3-cut flood resilience.

---

## 5. Verification & Provenance Manifest

- `data/khipu.db`: `607913034a0f478c5c792025d0c3cab8a9a8f05223ed6bc9c2990122a8c1c4db` (`MIT`, `khipulab/open-khipu-repository @ 4039ca51f4de661d80d0160596309c983a62a9c7`)
- `s142_andean_khipu_certificate.json`: canonical `result_sha256 = 286a2a120582883332570c1ebe2a9e534ee388bba1e31f3bfb070ab4c5a3d347`
- Pure-stdlib `/usr/bin/python3` verification:
  - `python3 -I -B verify_s142_andean_khipu_networks.py --check s142_andean_khipu_certificate.json` (`-I -B`, `-I -O -B`, `-I -B -W error` bit-identical)
  - `python3 -I -B test_s142_andean_khipu_r5.py` (`6/6 OK ×3 -I`, `0` AST floats, `0` bare `assert`s)
  - `aletheia mutate --max-mutants 0` (default & `--guards require_ok`) + AST `BoolOp` sweep + `aletheia audit-check --strict-ancestors --safety-scan --strict-unseeded`
