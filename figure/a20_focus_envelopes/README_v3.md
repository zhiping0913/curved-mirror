# Focus fields and propagation envelopes — attached-panel layout (v3)

Open `a20_focus_field_envelopes_v3.ipynb` and Run All. The source reads `reflection_focus.nc` and the confirmed `png/reflection_focus_flux_peak_vs_x.nc` directly; no previous notebook or cached output is needed. Editable parameters are in the first code cell. Outputs go to `results_v3/`.

Changes from v2 are layout only:
- Left Sx image and left profile share a border; both images directly touch their bottom profiles.
- Sx amplitude-unit label is shown only below the left profile; its bottom profile keeps its numerical ticks but has no repeated amplitude label.
- Main-panel corner text is only Sx and Bz.
- Windows, selected profiles, normalization, fields and propagation envelopes are unchanged.

Sx uses a nonnegative Reds scale [0, 25050.2923263104]; the single right-hand colorbar applies only to signed Bz/Bc. Sx profile ticks 0,1,2 mean (Sx/Sc)/10^4. By explicit request no color-range text remains inside the main panel.

Left/right windows are 4×3 and 16×12 lambda0, centered at x=57.33 lambda0 and y=0. Bottom cuts use the nearest native row y=-0.002 lambda0; the Sx left cut is at x=57.33 lambda0. Green dashed width boundaries on BOTH images come from the saved Sx scan; they are not independent Bz widths. Blue dashed bottom curves are scan peak-vs-position records, not the envelope of one snapshot. Orange focus markers identify the same width boundaries at the focus.

Physics is unchanged from v2: lambda0=.8um; Bc=me*omega0/e, Ec=c*Bc, Sc=epsilon0*c*Ec²/2. The analytic Sx diagnostic uses real(Ey_analytic*conj(Bz_analytic))/(2mu0), matching the reference script's direct-input focus diagnostic, with its Tukey/padding convention. No propagation solver, new time scan, or E_peak² substitution. Raw input Sx maximum25050.2923 and saved scan maximum25051.8229 are not artificially rescaled to match. The notebook does not claim byte identity between raw input and solver-projected evolution(0).

Final v3: all three source code cells executed successfully in 46.259 seconds in an existing CPU-restricted Jupyter kernel; the executed notebook is included. Exact persisted numerical metadata equality against v2, unchanged compute-cell source, touching rectangle boundaries, labels, no legends, and positive profile headroom were checked. Direct visual inspection found no material defects or label collisions. The prior canonical flux comparison remains 7.36e-16 relative Linf on three complete-x columns; it was not rerun for this layout-only request. No original Python/Slurm/input file, manuscript TeX, or Git remote was changed.
