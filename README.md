# Which Answers Must Be Kept Exactly?

Ruize Sun (Korea University), Fengshuo Liu (Imperial College London), and Ying LIU (The Hong Kong Polytechnic University).

Submitted to the AAAI 2027 MATH4AI Workshop as short paper #81. The main text and AI use statement end on page 3. The five-page PDF includes the references and Appendices A–D. [Submitted PDF](short-paper/one-bad-tolerance.pdf) · [OpenReview submission](https://openreview.net/forum?id=ZZDCPEIPrN)

In a Gaussian experiment, a reporting rule can use arbitrarily many decimal places and still lose information at a fixed tolerance. The paper identifies the exact report that a given sensor requires, if any. In the direct-observation example, omitting this report increases the asymptotic reference sample-size coefficient by at least 53% relative to an attainable rule with the same error guarantee.

## Manuscript and checks

- Build the [LaTeX source](short-paper/paper.tex) by running `latexmk -pdf paper.tex` in `short-paper/`. The bibliography and AAAI 2027 style files are included.
- The [claim ledger](CLAIMS.json) maps each result to the paper. The [proof and literature audit](audits/WORKSHOP_REVISION_2026-11-26.md) records the scope of Proposition 1 and its comparison with prior work.
- The [exact algebra](audits/main-example-exact.json), [stability derivation](audits/MAIN_EXAMPLE_STABILITY_zh.md), and [tolerance derivation](audits/TOLERANCE_JUMP_zh.md) support the worked example and Appendices A and C.
- Reproduce the numerical checks with `python3 audits/check_reference_sampling.py` from the repository root (requires NumPy). The [script](audits/check_reference_sampling.py) also runs the seeded stopping-time simulation described in the audit.
