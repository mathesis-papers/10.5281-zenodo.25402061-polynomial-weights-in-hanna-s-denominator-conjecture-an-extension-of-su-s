# Polynomial weights in Hanna's denominator conjecture: an extension of Su's theorem

An alternative recurrence proof of Su's Theorem 3.2 (2026): for integers
`q,r >= 2`, the coefficient of `x^n` in
`exp(sum_{m>=1} x^m/(m*q^(m^r)))` has reduced denominator
`q^(n^r) * product_{p|q} p^v_p(n)` at every positive index.
For `q=r=2` this is Hanna's conjecture in A174491 and A174490.
The constant coefficient is 1; all the A174490 numerators are positive and odd.

Theorem 4 extends the denominator formula to every nonlinear polynomial
`P(t)` with nonnegative integer coefficients and zero constant term:
`den([x^n] exp(sum_{m>=1} x^m/(m*q^P(m)))) = q^P(n) * product_{p|q} p^v_p(n)`
for `n>=1`. Every reduced numerator is positive and coprime to `q`.
For a prime-power base `q=p^a`, the denominator is `p^(a*P(n)+v_p(n))`.
For linear `P(t)=a*t`, the series instead equals `1/(1-x/q^a)`.
Corollary 6 includes the divisor-sum identity conjectured by Yanev in
A006519, Formula (June 30, 2017), previously proved by Sela Fried (2025),
Theorem 2: https://oeis.org/A006519/a006519.pdf . It also proves that
the product of the first `N` terms of A006519 is `2^(N-s_2(N))`,
with geometric mean tending to 2 and harmonic mean tending to 3/2.

## Files and build

`note.tex` is self-contained, with its bibliography included. Build with
Tectonic 0.17.0 using `tectonic note.tex`, or run `pdflatex note.tex` twice.
`note-v3.pdf` is the typeset note; compilation produces `note.pdf`.
`metadata.json` records the ordered creators,
license and source identity; `coverage.json` maps the mathematical statements
to their written proofs and the pinned Lean declaration.

The full-index proofs are in Sections 2–4. The pinned Lean declaration
`D5.S1.Recurrence.Algebraic.HannaQuadraticExponentialDyadicDenominator.result`
covers existence, the constant coefficient and denominator, and the exact
positive-index denominator formula for `q=r=2`:
https://github.com/the-omega-institute/trureturing/blob/074df09ddbbef1843ddb383577bfaa827f753e36/D5/S1/Recurrence/Algebraic/HannaQuadraticExponentialDyadicDenominator.lean
The general bases and powers, polynomial weights and numerator coprimality have written proofs in
the note. The finite calculations are separate illustrations.

## Exact arithmetic examples

With Python 3.10 or newer, run `python3 verify.py --output checks.json`.
The two recurrences are compared through index 64 for `(q,r)=(2,2)` and
through the explicitly recorded smaller ranges for four other pairs.
Four nonlinear polynomial examples and three linear boundary examples are
checked as well. The scaled integer recurrence for polynomial weights replaces
`n^r` by `P(n)` in the recurrence displayed in the note.
To compare the published tables as well, download
https://oeis.org/A174491/b174491.txt and
https://oeis.org/A174490/b174490.txt into a directory `data`, then run
`python3 verify.py --oeis-dir data --output checks.json`.
The included `checks.json` records the exact table hashes and finite ranges.
The OEIS files retain their own licenses and are not included in the archive.

Su's earlier proof is Theorem 3.2 of version 1, November 4, 2026:
https://doi.org/10.5281/zenodo.23940708 .

Creators: Haobo Ma (ChronoAI Pte Ltd, Singapore), then Wenlin Zhang
(National University of Singapore; ChronoAI Pte Ltd, Singapore).
License for the note and accompanying original files: CC BY 4.0.
