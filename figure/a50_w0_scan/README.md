# a0=50 waist scan: log y and mean-intensity beta (2026-12-06)

Open `a50_w0_intensity_power_slope.ipynb` in this directory and Run All in the established scientific Python environment on tiger-vis. Editable primary-source paths and plotting parameters are in the first code cell. Outputs default to `results/` relative to the notebook working directory. This notebook recomputes from primary NetCDF fields and full-2D time-scan CSVs, not an older notebook or cached tables. The large primary inputs and EM_analyzer environment are not bundled.

Human-confirmed fit: Ibar=(I_A+I_B)/2 at each w0, then equal-weight OLS ln(Ibar)=b+beta ln(P0). Four cases w0/lambda0=1,2.5,5,12.5, P0~0.054–8.395 PW; beta=0.6329438966 (displayed0.633). This is a descriptive four-point fit, not a universal power law or local derivative. In left-axis field units, the averaged intensity corresponds to sqrt((E_A^2+E_B^2)/2), not (E_A+E_B)/2. Only the fit uses the average; original two field estimates and shading remain.

All figure titles removed. Amplitude left/right vertical axes are logarithmic. Its upper-left legend contains `1D peak`, `two method`, and `Fit: beta=0.633`. The orange fit line is sqrt(I_fit/I_PER_EC2), with I_fit=exp(b)*P0**beta; no arrow remains. Beta describes intensity versus power, not amplitude versus power. x_peak legend is inside upper right; its y axis remains linear, with extra headroom for the legend. The weighted-gain companion keeps its previous external legend. Data, model bracket, normalization, target, harmonic estimator and primary extraction are unchanged. Shade is not a confidence interval/3D PIC; right intensity is plane-wave-equivalent, not simulated Poynting flux.

Git-authoritative location:
/scratch/gpfs/MIKHAILOVA/zl8336/Curved_surface/utility/writing/curved-mirror/figure/a50_w0_scan/

Old source was first imported verbatim as Git commit d5bdd54; this revision follows in Git. Figure2 remains untouched. Figure6 in main.tex uses the new plot and identifies the orange fit line. Earlier versions are retained in Git and in the sibling a50_fit_line_20261206_2122/before backup. No push is attempted while the separate authentication issue remains on hold. Compiled field PNG/PDF and clean source notebook are versioned; executed notebook is included in the delivery bundle but ignored by Git.
