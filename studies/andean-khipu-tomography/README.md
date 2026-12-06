# Andean Khipu Database Tomography & Pure-$\mathbb{Q}$ Andean/Amazonian Engineering Oracles (`Track S142`)

Archaeological Inca khipus encode exact hierarchical arithmetic sums across knotted cords, whereas a naive cord-level test of Urton's `S`/`Z` chirality parity hypothesis fails once knot geometry is separated from numeric value. Running a zero-float, stdlib-only exact-$\mathbb{Q}$ verifier across all `619` archaeological khipus (`54,403` cords, `110,677` knots, `37,111` positive-value cords) in the MIT-licensed Open Khipu Repository (`khipulab/open-khipu-repository @ 4039ca51f4de661d80d0160596309c983a62a9c7`, Zenodo DOI `10.5281/zenodo.18025748`, `khipu.db` SHA-256 `607913034a0f478c5c792025d0c3cab8a9a8f05223ed6bc9c2990122a8c1c4db`) produces three preregistered verdicts under `PREREG-W18` (`n2_claims = 0`):

1. **`G1` — Hierarchical Tree-Sum Checksums (`CONFIRMED`, `B = 1,000` within-khipu permutations, Holm-corrected in $\mathbb{Q}$):** All `3/3` primary sum invariants pass at `p_Holm = 4/1001` (`0/1,000` null exceedances) while the standalone-cluster negative control stays cleanly null (`12/269` vs `14.27` null, `p_Holm = 765/1001`): top-cord adjacent cluster sum **`49/165` vs `2.10` null (`23.3×`)**, pendant-cluster head sum **`95/3,258` vs `20.59` null (`4.61×`, `95` head vs `15` tail)**, and parent-to-subsidiary sum **`105/2,045` vs `70.04` null (`1.50×`)**.
2. **`G2` — Urton `S`/`Z` Chirality & `R`/`V` Attachment (`PARTIAL` — Numeric Parity `FALSIFIED` as Simpson's Paradox):** Naive cord-level `knot.DIRECTION` vs `v mod 2` yields an apparent `+230.30` odd-cord excess (`p_Holm = 5/1001`), solely because figure-eight `E` knots (`value = 1`, always odd) are `72.7% Z`-tied (`5,339 Z / 2,001 S`) while long `L` knots (`units 2..9`) are `47.6% Z`-tied (`10,973 Z / 12,091 S`). Restricting to `L` knots collapses the parity signal to exact null (`+3.91`, `p_Holm = 1/1`), matching null parity on cord `TWIST` (`477/1001`) and `R`/`V` attachment (`366/1001`). By contrast, within-khipu color-class clustering is `CONFIRMED` across all three binary signs (`p_Holm <= 5/1001`), and `R`/`V` attachment marks summation-cord role and nonzero status (`p_Holm = 4/1001`).
3. **`G3` — Pure-$\mathbb{Q}$ Andean Hydraulic/Seismic & Amazonian LiDAR Floodplain Oracles (`CONFIRMED`, `0` AST floats):** Exact rational Belanger hydraulic-jump head loss $(y_2 - y_1)^3 / (4 y_1 y_2)$ (`k = 1..5`), Housner (1963) mortarless dry-stone rocking contraction $r = (1 - \frac{3}{2}\sin^2\alpha)^2$ (`machu_picchu_stout_2_3` dissipates `120/169 = 71.01%` per impact, `9248/2197 = 4.21×` faster than a `1/4` slender column), and exact `Casarabe` (`2`-ring + `6`-spoke, `13` nodes, `24` edges) vs `Upano` (`4×4` grid, `24` edges) vs tree and ring flood-cut survival (`S2`: `1/1 > 68/69 > 0/1`) plus pure-$\mathbb{Q}$ Sylvester $LDL^\top$ $\lambda_2$ brackets (`11/8 > 3/5 > 29/50 > 2/5 > 19/50 > 6/25`).

## Offline vs. Live Database Verification (`WEIGHTS=0`, Zero Binary Bloat)

The `39.17 MiB` binary `data/khipu.db` is intentionally excluded from git and pinned via [`fetch_khipu_db.py`](fetch_khipu_db.py) (`MIT` attribution preserved in [`data/LICENSE`](data/LICENSE) and [`data/README.md`](data/README.md)):

- **Offline mode (`--check-offline`, default in CI):** Replays the entire `G3` pure-$\mathbb{Q}$ oracle from scratch, validates every rational invariant and `result_sha256` in [`s142_andean_khipu_certificate.json`](s142_andean_khipu_certificate.json), and runs the synthetic-SQLite R5 test suite (`live_db_checked: false` reported explicitly).
- **Full live archaeological recount (`fetch_khipu_db.py` + `--check [--replay-perms]`):** Downloads the SHA-256-pinned `khipu.db` and replays all `619` khipus, `54,403` cords, and `110,677` knots live against the sealed certificate.

```bash
# Offline pure-Q verification (3x -I bit-identical, zero external dependencies)
python3 -I -O -B -W error verify_s142_andean_khipu_networks.py --check-offline s142_andean_khipu_certificate.json
python3 -I -O -B -W error test_s142_andean_khipu_r5.py

# Full live 619-khipu recount from SHA-256-pinned MIT Open Khipu Repository
python3 -I -B fetch_khipu_db.py
python3 -I -O -B -W error verify_s142_andean_khipu_networks.py --check s142_andean_khipu_certificate.json
```
