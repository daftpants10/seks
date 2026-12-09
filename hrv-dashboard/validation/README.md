# validation

checks that `analysis/dfa.py` recovers known scaling exponents from 2-minute-length series (150 beats).

synthetic series come from the Fractality generator (`generate-fractal-signal`, spectral synthesis, one candidate per series so there is no selection on the measured alpha). `dfa-variability` gives a second alpha1 estimate for comparison. both packages are AGPL and are installed locally, not vendored.

result on 2026-12-09 (200 series per target):

| target alpha | ours mean (SD) | fractality alpha1 mean (SD) |
|---|---|---|
| 0.50 | 0.566 (0.089) | 0.572 (0.088) |
| 0.75 | 0.771 (0.101) | 0.780 (0.096) |
| 1.00 | 1.006 (0.111) | 1.011 (0.110) |
| 1.25 | 1.249 (0.129) | 1.267 (0.132) |

agreement between the two implementations: mean difference -0.010, SD 0.048, r = 0.985.
