# Curved-mirror manuscript

Main TeX source: `main.tex`. It includes the four-panel vector PDF as **Figure 2**, with a clearly marked caption area for the author to fill. The `\setcounter{figure}{1}` line is temporary: remove it when Figure 1 is added before this figure.

## Compile

```bash
mkdir -p build
latexmk -pdf -interaction=nonstopmode -halt-on-error -outdir=build main.tex
```

## Figure 2: authoritative editing location

`figure/figure2/` is a complete copied snapshot of the approved 2026-12-06 v4 shared-colorbar directory, renamed here as `figure2`. The earlier plotting directory was preserved as a backup, not deleted. Future notebook edits for this manuscript should be made in this Git working tree.

- Editable source: `figure/figure2/ultrathin_plasma_mirror_schematic_four_a0.ipynb`
- Figure included by TeX: `figure/figure2/results/ultrathin_plasma_mirror_schematic_four_a0_contact_sheet.pdf`
- PNG preview: same path with `.png` extension.
- Eight original low-resolution `.nc` inputs are included and tracked for reproducibility.

Open the notebook from its own directory and Run All with the documented Python packages. Its default paths are relative to the notebook working directory. If launching from the repository root, set `SCHEMATIC_ROOT` to the absolute `figure/figure2` path first. No older notebook/directory is required.

## Git workflow

Track manuscript source, clean editable notebook, required NetCDF inputs, published PNG/PDF, and provenance. The compiled manuscript PDF `build/main.pdf` is tracked and may be pushed. The `build/` directory is not ignored as a whole. Only TeX intermediates, compiler logs and internal push receipts are ignored there; generated executed notebooks, Jupyter kernel files and ZIP archives also remain local and ignored. The copied `install_run.sh` is historical provenance containing its original absolute output path: do not run it from this repository; use the notebook directly.

Before changing the notebook, check `git status` and preserve any collaborator edits. Review notebook/source and figure diffs, validate Run All and rendering, then commit the intended files explicitly. Remote publication (`git push`) is a separate action; the initial setup does not push.

`figure/figure2/README.md`, `VALIDATION.json`, `PLOT_SUMMARY.json` and checksums are frozen provenance from the accepted figure release. Their historical paths are not the new editing location. `figure/figure2/IMPORT_MANIFEST.json` records the byte-identical directory import.
