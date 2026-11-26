# AAAI 2027 MATH4AI Workshop

**Paper:** *Which Answers Must Be Kept Exactly?* — Ruize Sun.

**Target:** short paper for the second MATH4AI Workshop at AAAI-27, *Foretelling the Future of AI through Mathematical Foundations — From Learning Architectures to Trustworthy Agents*. This project is in preparation for submission.

- [Optimized author-review PDF](short-paper/one-bad-tolerance.pdf) and [source](short-paper/paper.tex). The main text and disclosure end on page 3; the complete file is five pages including references and Appendices A–D. Proposition 1 and Appendix D await the author's line-by-line check.
- [Four-page PDF without the pending sequential result](short-paper/without-sequential.pdf) and [source wrapper](short-paper/without-sequential.tex). This version uses the same source and excludes the 53% claim and Appendix D. Both drafts use the [AAAI-27 author kit](https://aaai.org/authorkit27/). Run `latexmk -pdf paper.tex` or `latexmk -pdf without-sequential.tex` from `short-paper/`.
- [New proof, source and numerical checks](audits/WORKSHOP_REVISION_2026-11-26.md), [claim ledger](CLAIMS.json) and [display-design supplement](short-paper/supplement/display.pdf).
- [MATH4AI revision brief](RESEARCH_PLAN_zh.md), [earlier research plan](AISTATS_PLAN_2026-11-24_zh.md), [historical results](RESULTS_zh.md) and [prior audits](audits/).

A dense set of reports preserves the best covering radius. At a fixed tolerance, it can lose information even with a sensor that distinguishes every state. For the direct Gaussian example, any format omitting one irrational midpoint has a reference sample-size coefficient at least 1.5387 times an attainable coefficient when the midpoint is available. The tenths example bounds the information loss under perturbations. With a different sensor, the reference reporting ceiling is 10% without that symbol and two observations give 95.45% with it, under the same uniform 5% error budget. The fixed-sensor criterion and the smallest cross-sensor list specify what to encode.

The [original research repository](https://github.com/sunruize93-cmyk/joint-answer-allocation-theory/tree/d363cb3e755bb18dc9064473c2f7dba41ddb379f) preserves the wider theory audit and the history before the workshop became a standalone project.

The organizers accept four-page short papers, excluding references and appendix, in AAAI format. The review is single-blind. Accepted papers are non-archival and appear on the workshop website. The CFP lists December 1, 2026 as the extended deadline. [Official call](https://sites.google.com/view/math4aiworkshop2027/call-of-papers) · [Submission portal](https://openreview.net/group?id=AAAI.org/2027/Workshop/MATH4AI)
