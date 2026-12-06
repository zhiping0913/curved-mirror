#!/usr/bin/env bash
set -euo pipefail
OLD=/scratch/gpfs/MIKHAILOVA/zl8336/Curved_surface/utility/plot/ultrathin_plasma_mirror_schematic_four_a0_20261022_v2_focus_visibility
NEW=/scratch/gpfs/MIKHAILOVA/zl8336/Curved_surface/utility/plot/ultrathin_plasma_mirror_schematic_four_a0_20261206_v4_shared_colorbar
# New target created separately; previous files never overwritten.
cd "$NEW"
for a in 20 50 100 250; do
 for kind in incident final; do
  f=a0_${a}_${kind}_Bz_lowres.nc
  test ! -e "$NEW/$f"
  cp -p "$OLD/$f" "$NEW/$f"
  cmp "$OLD/$f" "$NEW/$f"
 done
done
mkdir -p .jupyter/kernels/layout_cpu
cat > .jupyter/kernels/layout_cpu/kernel.json <<'EOF'
{"argv":["/scratch/gpfs/MIKHAILOVA/zl8336/.conda/envs/GPU_python/bin/python3","-m","ipykernel_launcher","-f","{connection_file}"],"display_name":"Python 3 (layout CPU)","language":"python"}
EOF
export JUPYTER_PATH="$NEW/.jupyter" MPLBACKEND=Agg JAX_PLATFORMS=cpu CUDA_VISIBLE_DEVICES='' OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
/usr/bin/time -f 'WALL=%e MAXRSS_KB=%M EXIT=%x' -o EXECUTION.resource /usr/licensed/anaconda3/2024.10/bin/jupyter-nbconvert --to notebook --execute ultrathin_plasma_mirror_schematic_four_a0.ipynb --output ultrathin_plasma_mirror_schematic_four_a0.executed.ipynb --ExecutePreprocessor.kernel_name=layout_cpu --ExecutePreprocessor.timeout=300 > EXECUTION.stdout 2> EXECUTION.stderr
cat EXECUTION.resource
sha256sum results/*.png results/*.pdf
