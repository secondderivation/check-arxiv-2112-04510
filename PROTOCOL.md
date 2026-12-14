# Review protocol for 2112.04510v3

Public edition of the first-pass protocol. The decision rules below are selected excerpts from the original records. Codes C1, C2 and so on refer to the original tests. S0 denotes a presentation issue, S1 a local calculation issue and V5 the later critique. Conditions describe planned tests, not outcomes. File names refer to the original analysis. The replay in this package uses saved summaries. [Source fingerprints](SOURCES.json) identify the original files and revisions.

Check the matrix rank, positive definiteness and parameter count. Compare the generalized least-squares baseline to Table 5 at printed precision.

## PROTOCOL.md (2026-12-08)

SHA-256 `9e01c257ff77d7b2919ee328388e61802aa19af594b0c00a98ffc71019af7116`

~~~text
- **C1.** dof = 3445 and C positive definite: `reproduced`. dof differs: record (S0 if a labelling issue: N in Table 5 is then not the data count).
- **C2.** H0, sigma_H0, b, Z_W, M_W, M_B, chi^2_dof each within the printed interval: `reproduced`. A last-digit difference: S0 note. H0 off by more than 0.1 or sigma_H0 by more than 0.05: `not reproduced` with the public files; S1 candidate only after checking the release version and published reanalyses (V5), since a release mismatch is the first explanation. Ambiguous column identification: that parameter `not_checked`.
- **C3.** Overlap: `reproduced`; otherwise S0 (table arithmetic).
- **C4.** Each item overlaps: `reproduced`; a miss: S0 (text arithmetic). No miss here moves the headline value.
~~~
