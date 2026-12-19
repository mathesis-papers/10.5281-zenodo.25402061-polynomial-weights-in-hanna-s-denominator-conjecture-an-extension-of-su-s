# Polynomial weights in Hanna's denominator conjecture: an extension of Su's theorem

**Authors:** Haobo Ma, Wenlin Zhang

We extend Su's theorem (2026, Theorem 3.2, p. 4) on Hanna's OEIS A174491, Formula conjecture (revision 11), by replacing monomial exponents with nonlinear polynomials having nonnegative integer coefficients and zero constant term. For Hanna's quadratic-weight formal exponential, the coefficient of x^n has reduced denominator 2^(n^2+v_2(n)) for every n>=1. A unique term of least prime-adic valuation in the coefficient recurrence determines the exact valuation; a local Euler product excludes other primes. For the polynomial weights and every integer base, the reduced numerators are positive and coprime to the base; in particular all the numerators in the paired entry A174490 are odd.

- PDF: [frozen public file](paper.pdf)
- DOI: [https://doi.org/10.5281/zenodo.25402062](https://doi.org/10.5281/zenodo.25402062)
- Concept DOI: [https://doi.org/10.5281/zenodo.25402061](https://doi.org/10.5281/zenodo.25402061)
- License: CC-BY-4.0
- Version: 3
- Mathesis record: [hanna-a174491](https://mathesis-omega-research.apps.chrono-ai.fun/papers/hanna-a174491?version=3)

## How to cite

Haobo Ma, Wenlin Zhang (2026). Polynomial weights in Hanna's denominator conjecture: an extension of Su's theorem. Mathesis, version 3. https://doi.org/10.5281/zenodo.25402062

## Statement progress

| Statement | Formalization status | Source | Verification basis |
|---|---|---|---|
| Theorem (s1) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/074df09ddbbef1843ddb383577bfaa827f753e36/D5/S1/Recurrence/Algebraic/HannaQuadraticExponentialDyadicDenominator.lean) | No public receipt |
| Lemma (s2) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/074df09ddbbef1843ddb383577bfaa827f753e36/D5/S1/Recurrence/Algebraic/HannaQuadraticExponentialDyadicDenominator.lean) | No public receipt |
| Corollary (s3) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/074df09ddbbef1843ddb383577bfaa827f753e36/D5/S1/Recurrence/Algebraic/HannaQuadraticExponentialDyadicDenominator.lean) | No public receipt |
| Theorem (s4) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/074df09ddbbef1843ddb383577bfaa827f753e36/D5/S1/Recurrence/Algebraic/HannaQuadraticExponentialDyadicDenominator.lean) | No public receipt |
| Corollary (s5) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/074df09ddbbef1843ddb383577bfaa827f753e36/D5/S1/Recurrence/Algebraic/HannaQuadraticExponentialDyadicDenominator.lean) | No public receipt |
| Corollary (s6) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/074df09ddbbef1843ddb383577bfaa827f753e36/D5/S1/Recurrence/Algebraic/HannaQuadraticExponentialDyadicDenominator.lean) | No public receipt |

## Prove a result from this paper

For a ready paper-owned target, read its statement, mathematical value and source in `lean/targets.json`, then the exact proposition in `lean/targets/TARGET_ID/Target.lean`. In GitHub's browser editor, edit `lean/proofs/TARGET_ID/Solution.lean` and optional helpers under `lean/proofs/TARGET_ID/Modules/`, then open one target per pull request. Read the **Mathesis paper proof** check on that revision. This route needs no local Rust or Lean build, NyxID API token or shared-request registration. See [CONTRIBUTING.md](CONTRIBUTING.md) for the proof declaration, optional local setup and other contribution routes.

Mathesis aggregates paper targets and existing shared requests in one task pool and leaderboard, preserving original proof evidence and existing credit eligibility. Original paper authors and proof contributors remain separate; `formalization/nodes.json` retains the projected statement evidence and attribution. If this repository has no ready paper-owned target, follow the target's linked action in the Mathesis task pool.
