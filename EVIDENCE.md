# SH0ES | Evidence and limits

[Reviewed preprint 2112.04510v3](https://arxiv.org/abs/2112.04510v3) · [Journal record](https://doi.org/10.3847/2041-8213/ac5c5b) · [Source versions, input URLs and checksums](SOURCES.json)

Use 5 log₁₀ H₀ as the fitted variable. The script applies first-order uncertainty propagation. The reported asymmetric errors cannot be recovered simply by this operation. The independent check left the two slope identities ungraded under its original selection rule. Later documentation of the slope does not change those grades. The match does not establish that the released matrices were the exact historical inputs.

## Source comparisons and saved results

Table 5 gives the baseline from the released linear system. The saved solution was 73.042819 ± 1.007148 km/s/Mpc with chi-squared 3552.76 for 3445 degrees of freedom. Transforming the logarithmic endpoints gives −1.000236 and +1.014123, compared with −0.98 and +1.03 in Section 5. Section 5.1 reports average percentile spacings of 0.98 and 1.06, which do not specify that exact pair. The [later release notes, lines 5–14](https://github.com/PantheonPlusSH0ES/DataRelease/blob/82af1443540fa9e046c317545c9b93cbbad573f8/SH0ES_Data/README.md#L5-L14) document a reference slope of −3.285 plus a fitted offset. These notes postdate the original column identification test.

## What the code checks

Convert the saved logarithmic fit and propagate its uncertainty. Check dimensions and reduced chi-squared. Run `python3 reproduce.py` from the extracted directory. The script verifies [values.json](values.json) before use. Its success covers these calculations only. The saved summaries are derived from the review, so this is not an independent analysis of raw observations. All other comparisons are documentary here.

[Original method excerpts](METHOD.md) · [Decision rules](PROTOCOL.md) · [Recorded review resources](PROVENANCE.json)

The DOI identifies the journal article. Version equivalence and absence of corrections are not assumed. Data calibration, complete posterior sampling and an independent identification of both slope columns remain outside the checked scope.
