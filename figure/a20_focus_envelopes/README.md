# Latest release: attached-panel v3 (Dec07 16:20 UTC)

Use **a20_focus_field_envelopes_v3.ipynb**, **results_v3/** and **README_v3.md**. All three final v3 code cells passed in 46.259 s. v2 and its documented internal harness issue below are retained historical evidence, not the current release.

---

# a0=20 focus snapshot with propagation envelopes

## Open and run
Open `a20_focus_field_envelopes_v2.ipynb` and Run All in a normal Python kernel with NumPy, SciPy, Matplotlib, xarray and EM_analyzer. Paths and window sizes are editable in the first code cell. The notebook reads the primary focus field and flux-peak aggregate directly; it has no dependency on earlier notebook versions, cached figures, or the internal validation runner.

Default case: `/scratch/gpfs/MIKHAILOVA/zl8336/Curved_surface/a0=20/2D/K=-0.005,ND_a0=0.30,L=0.00`.

Inputs:
- `reflection_focus.nc`: stored SI fields and coordinates, t=0 focus snapshot.
- `png/reflection_focus_flux_peak_vs_x.nc`: 81 existing propagation-scan peak/width records; explicitly confirmed by Zhiping Dec07 15:48 UTC. The older `reflection_peak_vs_x.nc` is NOT used.

Outputs are in `results_v2/`. The default full view spans are Sx: 4 by 3 lambda0, Bz: 16 by 12 lambda0. Both center on x=57.33 lambda0, y=0. The actual native bottom-profile row is y=-0.002 lambda0 (nearest to zero). The Sx transverse profile is at x=57.33 lambda0. No legend is drawn in profiles. There is exactly one Bz colorbar, label below; Sx uses its own Reds range stated within the panel. Sx profile ticks 0/1/2 explicitly mean Sx/Sc divided by 10^4.

## Meaning of the overlays
Green dashed curves on both main panels are the saved Sx transverse width boundaries; they are NOT separately measured Bz widths. Orange points identify their interpolated values at the focus x; orange dashed horizontal lines appear only in the Sx transverse profile. Blue dashed bottom curves are the saved Sx maximum and +/- absolute Bz maximum versus propagation position. They are scan envelopes, not the spatial envelope of one instantaneous focus snapshot.

Sx is analytic-field averaged Poynting flux, not instantaneous Ey*Bz/mu0 and not E_peak squared. The notebook implements exactly the direct-input focus diagnostic in step 2 of the reference script (Tukey edge treatment, zero padding, analytic x filter). No Maxwell solver or new propagation scan is executed. The pre-existing scan envelopes used the solver; this notebook does not assert identity between raw focus input and a solver-projected evolution(0). Direct input Sx maximum is 25050.2923263104; the scan maximum is 25051.822881736098. These are deliberately not rescaled to agree. Bz is the raw stored signed field divided by Bc.

Only y is decimated for displaying the field maps; native x sampling and all profile samples are retained. The underlying calculation and selected profiles use full-resolution input. Changing the display windows in the source notebook does not require or consult another version.

## Validation and retained history
The full three production code cells were run in an existing Jupyter kernel with CPU-only computation. A separate fourth internal validation cell compares three complete-x columns against the canonical EM_analyzer flux routine, tests exact profile and overlay arrays, checks profile headroom and one colorbar/no legends. The delivered notebook is the editable source. All three final production cells completed; the subsequent internal validation cell passed the numerical/profile/colorbar checks, then failed its last metadata comparison because in-memory window tuples were compared with JSON lists. The final run is therefore NOT described as an all-green four-cell run, and no final executed-notebook artifact is claimed. A separate serialization-normalized comparison of the persisted JSON proves exact numerical metadata identity without another computation. `FINAL_ACCEPTANCE.json` records this closure; the failed log is retained. Input SHA256/stat records are in `INPUT_PROVENANCE.json`; inputs are unchanged across execution.

Initial harness v1 failed before any notebook cell because nbformat was not installed. No software was installed; the existing jupyter_client runner was used instead. The first rendered draft had y tick/label interference with its left profile and ambiguous placement of a scientific multiplier. v2 moves the common y labels outside the whole left block and uses explicit divided-by-10^4 units. Original drafts and failed logs remain in the directory, excluded from Git and this delivery bundle. Compute-cell source and numerical metadata are unchanged. Original propagation Python/Slurm files and primary NetCDF inputs were not modified. No Slurm job, manuscript TeX edit, Git push or credential changes were performed.
