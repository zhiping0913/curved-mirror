# a0=20 reflection spectra — unified palette and target-radius legend

Use `reflection_spectrum_a20_target_R.ipynb` (Run All) or `plot_spectrum_a20_target_R.py`. ROOT and OUT_DIR are editable/env-overridable near the top; outputs default to results/ under the current working directory. Script and notebook contain identical logic, with no dependency on the old plotting script or prior output CSVs. Primary existing spectrum NCs are not bundled.

This is a presentation-only revision of the explicitly requested script: the same1D reflection_spectrum.nc and four2D reflection_spectrum_kr.nc are read, retaining variable selection, normalized frequency/intensity values, finite-positive filter and sorting. No spectrum re-extraction or replacement by focus-slice spectra was requested/performed. In particular these radial2D spectra are not the previously delivered focal-line harmonic amplitude ratios.

Palette:1Dblack;flat#0072B2;R/lambda0=500#E69F00;200#009E73;125#CC79A7. Legend uses the same target-radius names and1D reference, one external legend below the axes; no title. Existing x[0.5,30],y[1e-8,1]log, f/f(0),I(f),line widths/styles retained. No marker resampling or normalization changes.

Validation: one ordinary Jupyter cell4.6722s PASS; five plotted arrays exactly equal outputs of the original infer_curve function on the same current spectrum files; five source SHAs unchanged. CSV is now correctly quoted for comma-containing source paths, with full row/path/value roundtrip. Figure layout/PDF text and vision pass. Original script and original output directory are untouched. No main.tex or figure-number assignment, no Git push.

## Figure3 presentation revision (2026-12-07 00:53UTC)
This latest layout supersedes the earlier standalone legend/layout description above. Figure3 is vertically ordered (a) spectrum, (b) waveform, (c) phase, (d) gain. The two notebooks remain independent. Only spectrum(a) has a legend, inside its upper-right corner; the waveform/phase/gain output has none. Panel letters are added without titles. Figure dimensions are adjusted for a single manuscript page. All spectrum and waveform/harmonic numerical tables are byte-identical to the preceding releases. See FIGURE3_VALIDATION.json; prior VALIDATION.json retains numerical/source provenance and historical layout review.
