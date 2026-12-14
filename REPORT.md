# A Comprehensive Measurement of the Local Value of the Hubble Constant with 1 km/s/Mpc Uncertainty from the Hubble Space Telescope and the SH0ES Team

[2112.04510v3](https://arxiv.org/abs/2112.04510v3) · Review 0.1.0-rc2

**Reproduced in scope.** The released distance ladder gives H₀ = 73.04 ± 1.01 km/s/Mpc, matching the baseline result.

**Limit:** The asymmetric fit errors remain unexplained. This tests the released linear system only.

## Checked scope

- SH0ES · Check the matrix rank, positive definiteness and parameter count. Compare the generalized least-squares baseline to Table 5 at printed precision.

Not checked: Data calibration, complete posterior sampling and an independent identification of both slope columns

## Review record

| Claim | Method | Outcome / adequacy | Evidence |
|---|---|---|---|
| review-1: Table 5 baseline — Solving 3,492 equations with 47 fitted parameters gives 73.042819 ± 1.007148 km/s/Mpc. Reduced chi-squared is 1.0313 for 3,445 degrees of freedom. | independent\_implementation | held:reproduced / pass | [EVIDENCE.md](EVIDENCE.md) |
| review-2: Section 5.1 and fit interval — The symmetric uncertainty reproduces. The available posterior description does not establish the reported asymmetric pair of −0.98 and +1.03. Later documentation gives the reference period slope of −3.285. | source\_check | held:discrepancy / pass | [EVIDENCE.md](EVIDENCE.md) |

[Protocol and provenance](PROTOCOL.md). This review record is retrospective.

## Review provenance

Claude carried out the first check. Codex checked the selected results separately before comparison. Recorded model settings and usage appear in PROVENANCE.json.

Tools: Claude (first review); Codex (independent check and critique); Python. Human involvement: The project owner selected the scope and reviewed the scientific outcome.

## Replay

~~~sh
python3 reproduce.py
~~~

Python 3.11 or later, standard library only. Convert the saved logarithmic fit and propagate its uncertainty. Check dimensions and reduced chi-squared. The full analysis and documentary observations are outside this replay.
