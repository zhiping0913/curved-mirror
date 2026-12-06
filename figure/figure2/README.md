# Four-a0 contact sheet — shared-colorbar layout (2026-12-06 v4)

Open `ultrathin_plasma_mirror_schematic_four_a0.ipynb` from this directory and Run All in an ordinary Python Jupyter kernel with numpy, matplotlib, xarray, h5netcdf and h5py. Paths and presentation parameters are near the top. Output PNG/PDF is in `results/`; eight unchanged NetCDF inputs are bundled next to the notebook, so older versions are not required.

Changes: one shared right colorbar, Bz/Bc below it; no panel legends/titles; a0/W0 labels inside bottom-right; left-column y ticks/labels and bottom-row x ticks/labels only; removed the old commented focus-outside-display assertion. Off-view markers are clipped to their panel; their coordinates are unchanged.

The exact requested live executed notebook had x/y limits ±40 λ0 and a seismic ±200 scale, with |Bz/Bc|>10. These live settings, cached fields, target, arrows and beam geometry are retained. Colorbar ticks now explicitly span the full unchanged ±200 range. This is not a new PIC run, new propagation, or a source-deck provenance re-audit. W0 in the panels is the plotting waist. Historical a0=250 cache provenance uses source W0=2.5 λ0 and plotting W0=1 λ0; this layout revision does not resolve or change source metadata.

Original v2 and failed v3 layout preflight remain untouched. Final v4 passed ordinary Jupyter CPU execution, cache/geometry equality checks, rendered tick-bounding-box checks, PDF text checks and direct visual inspection. See VALIDATION.json.

HPC directory:
/scratch/gpfs/MIKHAILOVA/zl8336/Curved_surface/utility/plot/ultrathin_plasma_mirror_schematic_four_a0_20261206_v4_shared_colorbar/
