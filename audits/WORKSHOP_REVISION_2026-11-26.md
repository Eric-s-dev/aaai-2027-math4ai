# Fixed tolerance, dense formats and reference sample size

This is an internal audit of the revision after the university-email update. The mathematical review and the finite simulation below were performed by a model. The new sequential proposition and Appendix D await the author's line-by-line review. The companion PDF omits both. Neither PDF has been submitted.

## Sources and scope

- Micchelli and Rivlin, *A Survey of Optimal Recovery*, 1977, pp. 1–54, provides the recovery background. DeVore, Foucart, Petrova and Wojtaszczyk, *Constructive Approximation* 49 (2019), 461–508, explicitly give the midpoint and half-span for a scalar quantity in §2.2, Eq. (2.11). Optimizing a restricted center's radius is explicit in Paruchuri–Chatterjee, Eq. (2). A dense set preserves the infimum by the 1-Lipschitz inequality. [Springer chapter](https://link.springer.com/chapter/10.1007/978-1-4684-2388-4_1) · [Springer article](https://link.springer.com/article/10.1007/s00365-018-9433-7) · [Eq. (2.11)](https://foucart.github.io/publi/DFPW_recovery_final.pdf#page=9) · [Restricted centers](https://doi.org/10.1016/j.sysconle.2023.105648)
- Garivier and Kaufmann, COLT 2016, PMLR 49, 998–1027, Theorem 1, gives the fixed-confidence information lower bound in best-arm identification. Degenne and Koolen, NeurIPS 2019, vol. 32, §2 assumes a finite answer domain and one-parameter canonical exponential families. Their Theorem 1 bounds the expected stopping time for multiple answers with sub-Gaussian arms; their definition allows nontermination. They also discuss an oracle tuned to a fixed reference. The present proof groups all outputs into two error events; in the direct example a reduction to their finite problem on three models and two signs is possible. The claim of interest is the persistent quantitative penalty of dense exclusion in this identifiable model. [COLT record and paper](https://proceedings.mlr.press/v49/garivier16a.html) · [NeurIPS record](https://papers.neurips.cc/paper_files/paper/2019/hash/60cb558c40e4f18479664069d9642d5a-Abstract.html) · [§§2–3 and Theorem 1](https://proceedings.neurips.cc/paper_files/paper/2019/file/60cb558c40e4f18479664069d9642d5a-Paper.pdf)
- A fresh model reader received the mathematical statement without the conversation history. It checked scalar optimal recovery, restricted centers, uncertainty budgets, generalized inverses and Poiani et al. The classical midpoint, inverse plateau interpretation and set-containment optimization all have antecedents. Within this targeted search the reader found no explicit prior theorem identifying the best remaining score with the larger of the two cheapest edge costs after a dense format omits the unique center. This is a short geometric consequence; it does not establish priority. [Uncertainty budgets, Eqs. (5)–(6)](https://web.mit.edu/~jaillet/www/general/jjns-ijoo-22.pdf#page=4) · [Generalized inverses](https://people.math.ethz.ch/~embrecht/ftp/generalized_inverse_springer.pdf)
- Poiani, Bernasconi and Celli, Appendix F.1, show a finite-net penalty and an identifiability failure after discretization. Their full-version Assumption 3 is a separate uniform requirement. For rational centers tending to b, any ball containing b has common-alternative cost at least J(b), even if the set of common alternatives is empty (cost infinity). The centers themselves score at most R(b). This excludes the regularity premise in the direct example. We make no claim about the validity of the sequential theorems under their stated assumptions. [PMLR record](https://proceedings.mlr.press/v300/poiani26a.html) · [Full-version assumptions](https://arxiv.org/html/2505.22473v2#S3) · [Appendix F.1](https://arxiv.org/html/2505.22473v2#A6.SS1)

## Appendix D for the author's check

1. The Gaussian sensor and the error budget are the same in the two formats. An infinite stopping time counts as infinite in the reference expectation. On each side of the omitted midpoint, every report is strictly wrong at the indicated contact, including reports that also fail at the reference.
2. At a bounded horizon N, summing stopped likelihood identities on the event E yields P_u(E, τ≤N, Zτ≥−(1−η)L) ≤ exp((1−η)L)P_v(E) ≤ δ^η. The sum avoids an assumption of uniform integrability at an unbounded stopping time.
3. For a witness of cost c>0, Var(d S_N)=2cN. Exponential martingale maximal inequality with parameter ηL/(2cN) bounds the probability of crossing −ηL by exp(−η²L²/(4cN)). A shared horizon with c≤R controls both sides before taking δ→0 and then η→0. A single zero-cost witness contributes at most δ. R=0 means **both** costs vanish and yields 2δ for the entire finite stopping event.
4. At time n, the symmetric Gaussian interval excludes the truth with probability at most δ/[n(n+1)]. Summing yields uniform error control for any number of candidate reports certified against that same interval. For J finite and positive, set h=√(2J), 0<t<h/2. From n₀=ceil(2L/(h−2t)²) onward, c_n≤h−t for small δ: the derivative of log(2n(n+1)/δ)/n has the sign of 1+n/(n+1)−log(2n(n+1)/δ), eventually negative uniformly. A failure to stop by n then has probability at most 2exp(−nt²/2). Its summed tail is negligible relative to L. Take δ→0 before t→0. If J=∞ there is no wrong state and no data are required.
5. In direct observation the reference-tuned upper rule can be supplemented by enumerating rationals to achieve almost sure termination at every state, since the target is continuous and the tolerance positive. The general result only controls reference latency. Both the confidence radius and all output tests are functions of observations and the known specification.
6. The ratio is a comparison of **asymptotic leading coefficients** with an attainable same-budget rule. It does not imply that every finite-confidence comparison incurs exactly 53%. The distinct sensor with identical contact laws gives a probability bound and, with b, the two-sample certificate.

## Numerical self-check (excluded from the manuscript)

Run `python3 audits/check_reference_sampling.py`. The script brackets the decreasing right crossing by exact rational cubing, checks the tolerance and Gaussian tail inequalities, and simulates the actual confidence-set rule for the single output b under direct observations at zero. The strictly wrong set is (s,1]. No paths were truncated. With r=0.793700526, b=0.472470394 and s=0.984553969, the coefficient ratio is 1.538742.

Seed 20261126, NumPy PCG64, 4,096 independent paths per level. The last column is the estimated standard error across paths.

| log(1/δ) | J × mean stopping time / log(1/δ) | MC standard error |
| ---: | ---: | ---: |
| 3 | 3.0982 | 0.0284 |
| 10 | 1.8080 | 0.0105 |
| 30 | 1.3300 | 0.0050 |
| 100 | 1.1167 | 0.0024 |
| 300 | 1.0465 | 0.0013 |
| 1000 | 1.0163 | 0.0007 |

The ratios move toward one as the confidence requirement tightens. This check exercises the stopping-rule implementation; the asymptotic claim uses the proof.
