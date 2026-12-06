# Unified 1D scan — combined 2×2 layout

Open `unified_1D_scans_2x2.ipynb` here and Run All in the existing tiger-vis scientific Python environment. Paths, axis scales/limits, figure size, colors and markers are editable in the first CONFIG cell. Output defaults to the local `results/` directory. The source is self-contained relative to the primary reflection.nc files and EM_analyzer; it does not load previous notebooks or output tables. Primary fields/environment are not bundled.

Top: normalized peak Sx. Bottom: fractional HHG efficiency (not percent). Left: N/a0. Right: ND/a0. Only the lower-left panel contains the a0 legend, at its lower-left corner. Only bottom panels have x labels/tick labels. No titles, subtitles or footer text. Scientific definitions and limitations remain in the notebook markdown; these have not been removed from the method.

All 172 points, original curves/colors/markers, axis limits/scales and fraction conversion are unchanged from the explicitly referenced executed v3 notebook. The harmonic band remains9.5–200.5 with the3T0 incident reference. Different target models are not made physically equivalent by sharing an axis.

Validation: primary computation cells executed successfully, producing byte-identical CSV/JSON. The first plotting pass was stopped by a validator mistakenly including locator ticks outside the visible axes. Original failed source/logs are retained outside this repository in utility/writing/unified_2x2_diagnostic_2156/failed_first_run. The corrected plotting path passed in a fresh Jupyter kernel on those same primary-extracted data, with no repeated science calculation. Final PNG is byte-identical to the inspected diagnostic preview. This is split execution evidence, not a newly completed five-cell Run All receipt. See VALIDATION.json and PLOT_EXECUTION.json.

The original v3 directory is unchanged. No manuscript figure number or TeX insertion was requested; main.tex/build/main.pdf are untouched. No Git push was attempted.

## Label revision 2026-12-06 22:44UTC
Upper ylabel is G_1D^2; lower ylabel is eta_HH. Data/curves/scales and the complete panel pixels are unchanged; only the left margin labels changed. Caption retains the explicit G_1D^2=Sx_peak/(a0^2 ScM) definition. LABEL_VALIDATION.json is current label-revision evidence; VALIDATION.json/PLOT_EXECUTION.json retain the earlier 2x2-layout execution history. Production notebook still reads primary fields; this display-only check reused the verified source table without recomputation.
