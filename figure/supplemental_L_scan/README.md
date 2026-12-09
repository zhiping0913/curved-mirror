# Figure S1 — Thick and ultrathin target scans (2 × 2)

Run All in an ordinary Python kernel with NumPy and Matplotlib. Display/path settings are in the first code cell. All scientific values are embedded in this notebook; deleting older notebooks or plotting directories does not break it.

- Left: original thick-target $a_0=20$ and $50$ scans against $L/\lambda_0$. The original 14 rows per curve are retained; the default window displays 11 each. No thick-target $a_0=100$ L scan is invented.
- Right: requested rectangle-scan notebook's $a_0=20$ and $100$ datasets, now plotted against each row's actual $D/\lambda_0$, sorted by D. At fixed $ND/a_0=0.30$, $D=6/N$ for $a_0=20$ and $D=30/N$ for $a_0=100$. Thus identical N values do NOT have identical D coordinates across curves. All 12+11 rows, including two direct N=350 samples, are retained. The default window displays 10+7 markers.
- Upper row: original gain metrics. Thick sources use `Sx_peak_over_a0sq_ScM` (max Sx); thin sources use `max_abs_Sx_over_a0sqScM` (max abs Sx), with the N=350 records' `peak_abs_Sx_over_a0sqScM`. These are original native moving-frame metrics, not squared rounded amplitudes. No peak selector was silently replaced.
- Lower row: original H9.5–H200.5 efficiency, displayed as a fraction on a logarithmic axis. Thick energy-fraction values are unchanged; thin source percent values are divided by 100. Original incident-energy references are retained, not recomputed or standardized here.
- Thick targets: N=66.6667 (a0=20),125 (a0=50), D+L=3. Thin targets: L=0, ND/a0=.30, with density and thickness varying together. This figure is not a matched-model causal thin/thick advantage test.
- Figure1 palette: blue circles a0=20, orange squares a0=50, green triangles a0=100. The lower-left legend identifies all three colors across the full figure; the lower-right legend identifies bold black-edged N=350 samples in both right panels.
- X axes are shared within each column; y axes are shared within each row. Default x ranges are0..0.3; x labels/tick labels appear only on the bottom row. Line segments connect all discrete samples and are clipped to the display window; only in-window sample markers are drawn. No fit, peak arrow or vertical N=350 line is added.

This is a replot of the explicitly requested frozen metrics, NOT a primary-field extraction, simulation rerun, convergence check or new physics inference. Source paths/checksums are recorded separately in PROVENANCE_2x2.json.
