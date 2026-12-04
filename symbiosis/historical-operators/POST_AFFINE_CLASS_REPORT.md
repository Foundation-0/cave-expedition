# Post's affine class and the Bamana code

A companion check for `symbiosis/historical-operators`. It places the family this package already certifies as its Bamana item inside Emil Post's 1941 classification of Boolean functions.

**Status: 3 December 2026. Not reviewed by a person. Known mathematics, re-verified (`N0`). No ledger row is added and `verification/AUDIT_LOG.md` is untouched.**

- **Schema version:** `cave-expedition.historical-operators-post-affine-class.v1`
- **Arithmetic domain:** `exact_Z_F2_stdlib_zero_floats_zero_logs` (`int` only; zero float literals, zero `float()` calls, zero `math.log`, zero bare `assert` statements)
- **Certificate payload SHA-256:** `f177b7501d31530d54b98f666520aa13b665120c5c56ba38dab358a4f6b8770a`
- **Sealed certificate SHA-256:** `461e6283200777fb45f75515c414708abe9fcfa8e5345356eb02727a24ef4cf7`

## 1. What this adds

`verify_historical_operators.py` certifies, in Theorem Family 2, the 32 affine Boolean functions on GF(2)^4 as the first-order Reed–Muller code RM(1, 4), under the name Bamana (`bamana_rm14_codewords = 32`).

Post showed that a set of connectives can build every Boolean function exactly when it lies inside none of five classes:

| Class | Its members |
|---|---|
| zero-preserving | send all-false to false |
| one-preserving | send all-true to true |
| monotone | never fall when an input rises |
| self-dual | negating every input negates the output |
| affine | a sum modulo 2 of some inputs and a constant |

The fifth class, taken at four inputs, is the family the package certifies. So that family is one of the five obstructions in Post's test, with nothing changed.

**What is and is not checked.** The package builds its code *as* the affine functions, so the statement "the Bamana code is affine" holds by construction and is not a finding. This file checks three other things: that two definitions of the affine class which share no code with the package's formula give the same 32 truth tables; that Post's test is right on every set of two-input connectives; and what the affine class does there as an obstruction.

## 2. Results

Every number below is **Computed** by `verify_post_affine_class.py` and stored in `post_affine_class_certificate.json`.

### P1. Three routes to one family of 32

| Route | How the family is produced | Count |
|---|---|---:|
| A | The package's formula `c0 + a.x`, over the package's own 16 points (`pingala_nasta_bits`) | 32 |
| B | All 65,536 four-input functions are put through the binary Möbius transform; those with no term of degree two or more are kept | 32 |
| C | The four inputs are closed under XOR and NOT until nothing new appears | 32 |

- The three routes give the same set of truth tables.
- The package's live values are read at run time: `bamana_rm14_codewords = 32` and `bamana_rm14_orth_a16_verified = true`.
- Weights: 1 table of weight 0, 30 of weight 8, 1 of weight 16. Any two tables differ in 8 places (480 pairs) or 16 places (16 pairs). The family is closed under addition.
- Controls. Degree at most two gives 2,048 functions, not 32. Of the 512 ways to change one bit of one table, none stays in the family. A point order that repeats a point is refused.

### P2. Post's test on every set of two-input connectives

- There are 16 two-input connectives and 65,535 non-empty sets of them. For each set the closure under composition was computed by brute force and compared with Post's test. **They agree on all 65,535.**
- 64,800 sets are complete and 735 are not. Exactly two connectives are complete alone: NOR and NAND. There are 26 distinct closures.
- Control: the test was rerun with one class left out. The number of sets it then gets wrong equals the number of sets blocked by that class and no other.

| Class left out | Sets misjudged |
|---|---:|
| zero-preserving | 216 |
| one-preserving | 216 |
| monotone | 12 |
| self-dual | 0 |
| affine | 212 |

- **For 212 sets the affine class is the only thing standing between the set and completeness.** One of them is XOR with the constant true.
- The zero for the self-dual class has a plain cause: at two inputs its four members (X, Y, NOT X, NOT Y) are all affine. It is needed from three inputs on. Witness: the pair of three-input majority and NOT has a member outside each of the other four classes, and everything built from the two is one of 16 self-dual functions out of 256.

### P3. The affine class on the two-input slice

- 8 of the 16 two-input connectives are affine: FALSE, TRUE, X, Y, NOT X, NOT Y, XOR, XNOR. The parity test and the degree test pick the same 8.
- XOR and TRUE generate exactly these 8. All 512 compositions of affine connectives are affine.
- Adding any one of the other 8 connectives to XOR and TRUE generates all 16.
- AND with XOR generates exactly the 8 zero-preserving connectives; adding TRUE makes the set complete.
- Applied to any two of the four inputs, an affine connective always gives one of the 32 (96 of 96), and a non-affine connective never does (0 of 96). 22 of the 32 can be written this way. The other 10 need three or four inputs.

## 3. Evidence labels

| Label | What carries it |
|---|---|
| **Computed** | Everything in section 2. |
| **Source-checked** | Post's classification and its five classes; Peirce's 1880 manuscript on a single sufficient connective, printed in 1933; Stamm's 1911 publication preceding Sheffer's of 1913. These were read on 3 December 2026 for the study this check comes from, in the pages linked in section 6. They were not read again for this file. |
| **Recalled** | That the affine functions of m inputs are the code RM(1, m). Textbook coding theory, not read this session. The publication details of Post's monograph in section 6. |

## 4. Scope and limits

- **No ethnographic claim.** The package attaches the name Bamana to GF(2)^4 and to this code. This file takes that attribution as given and does not examine it.
- **The exhaustive test covers two-input connectives only.** Post's theorem for all arities is his; it is not proved here. The three-input witness is one example, not a classification.
- **Known mathematics.** Post's classification dates from 1941 and the identity between affine functions and RM(1, m) is standard. Nothing here is claimed as new.
- **Bound to the sibling verifier.** `verify_post_affine_class.py` imports `verify_historical_operators.py` for the point order and the two live values. If those names change, this check fails closed.
- No Lean formalisation.
- **Mutation testing is not shown.** `aletheia mutate` finds 175 sites in the verifier. One was run and was killed; the full run was not done, so the verdict is `NOT_SHOWN`. The command is in section 5.

## 5. How to run

```bash
python3 -I -B symbiosis/historical-operators/verify_post_affine_class.py --check
python3 -I -B symbiosis/historical-operators/verify_post_affine_class.py --json
python3 -I -B symbiosis/historical-operators/test_post_affine_class_r5.py
```

The first command recomputes everything and compares it byte for byte with the committed certificate. The second prints the certificate. The third runs 23 tests: known answers, guards, must-fail controls in which each route, each class and the package binding is broken in turn, and forged certificates with recomputed hashes. All three pass under `-I -B`, `-I -O -B` and `-I -B -W error`.

The mutation run that was not completed here (about 35 seconds of processor time per site):

```bash
aletheia mutate symbiosis/historical-operators/verify_post_affine_class.py --work-root symbiosis/historical-operators --guards require_ok --max-mutants 0 --test-cmd "python3 -I -B test_post_affine_class_r5.py"
```

## 6. Sources

- E. L. Post, *The Two-Valued Iterative Systems of Mathematical Logic*, Annals of Mathematics Studies 5, Princeton University Press, 1941. (Recalled citation; the book was not read.)
- Post's lattice: https://en.wikipedia.org/wiki/Post%27s_lattice
- Peirce, Stamm and Sheffer: https://iep.utm.edu/sheffers/ and https://en.wikipedia.org/wiki/Sheffer_stroke
- The study this check comes from: https://github.com/Foundation-0/hist0ria/pull/1 (`excavations/other-houses`, Thread 5).
