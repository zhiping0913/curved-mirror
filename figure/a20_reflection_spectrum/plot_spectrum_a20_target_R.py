#!/usr/bin/env python3
"""Compare normalized reflection spectra: 1D ND_a0=0.30 vs 2D ND_a0=0.30 at different K.

Runs on tiger-vis. The NetCDF variable names differ, so this script infers the
1D spectrum data variable and its normalized-k coordinate from 1D numeric arrays.
"""
from __future__ import annotations

from pathlib import Path
import re
import sys
import os,json,hashlib
import csv as csvlib

import numpy as np
import xarray as xr

import matplotlib
import matplotlib.pyplot as plt
matplotlib.rcParams.update({'font.size':13,'axes.labelsize':16,'axes.titlesize':16,'xtick.labelsize':12,'ytick.labelsize':12,'legend.fontsize': 11,'pdf.fonttype':42,'ps.fonttype':42})
ROOT = Path(os.environ.get('ROOT','/scratch/gpfs/MIKHAILOVA/zl8336/Curved_surface'))
OUT_DIR = Path(os.environ.get('OUT_DIR',str(Path.cwd()/'results')))
OUT_DIR.mkdir(parents=True, exist_ok=True)

ONE_D = ROOT / 'a0=20' / '1D' / '45' / 'ND_a0=0.30' / 'reflection_spectrum.nc'
TWO_D_BASE = ROOT / 'a0=20' / '2D'
K_VALUES = ['+0.000', '-0.002', '-0.005', '-0.008']
TWO_D = [TWO_D_BASE / f'K={K},ND_a0=0.30,L=0.00' / 'reflection_spectrum_kr.nc' for K in K_VALUES]


def target_radius_label(k: float | str) -> str:
    """Map stored dimensionless K*lambda0 to target |R|/lambda0=1/|K*lambda0|."""
    kval = float(k)
    if np.isclose(kval, 0.0, rtol=0.0, atol=5e-7):
        return r"$|R|/\lambda_0\to+\infty$ flat"
    radius = 1.0 / abs(kval)
    rounded = int(round(radius))
    if not np.isclose(radius, rounded, rtol=0.0, atol=1e-9):
        raise ValueError(f"Non-integral |R|/lambda0={radius} for K={kval}")
    return rf"$|R|/\lambda_0={rounded}$"


def _numeric_1d_vars(ds: xr.Dataset):
    for name, da in ds.variables.items():
        if da.ndim == 1 and np.issubdtype(da.dtype, np.number):
            yield name, da


def infer_curve(path: Path):
    if not path.exists():
        raise FileNotFoundError(path)
    ds = xr.open_dataset(path)
    print('\n===', path, '===')
    print('dims:', dict(ds.sizes))
    print('coords:', list(ds.coords))
    print('data_vars:', list(ds.data_vars))

    # Prefer known normalized-k coordinate names.
    coord_candidates = [
        'k_rho_over_k0', 'k_over_k0', 'k_over_k0_coordinate', 'k_coordinate_over_k0',
        'k_norm', 'k', 'kr', 'k_rho', 'k_x_over_k0', 'omega_over_omega0',
    ]
    coord_name = None
    for c in coord_candidates:
        if c in ds.variables and ds[c].ndim == 1 and np.issubdtype(ds[c].dtype, np.number):
            coord_name = c
            break

    # Prefer spectrum/intensity data variables, but exclude likely coordinates.
    data_name = None
    preferred_data = [
        'Bz_spectrum_intensity_kr', 'spectrum_intensity_kr', 'spectrum_intensity',
        'reflection_spectrum', 'I_of_kr', 'I', 'intensity', 'spectrum',
    ]
    for d in preferred_data:
        if d in ds.data_vars and ds[d].ndim == 1 and np.issubdtype(ds[d].dtype, np.number):
            data_name = d
            break
    if data_name is None:
        for name, da in ds.data_vars.items():
            lname = name.lower()
            if da.ndim == 1 and np.issubdtype(da.dtype, np.number) and ('spectrum' in lname or lname.startswith('i')):
                data_name = name
                break
    if data_name is None:
        one_d_data = [(name, da) for name, da in ds.data_vars.items() if da.ndim == 1 and np.issubdtype(da.dtype, np.number)]
        if len(one_d_data) == 1:
            data_name = one_d_data[0][0]
    if data_name is None:
        raise RuntimeError(f'Could not infer 1D numeric spectrum data variable in {path}; data_vars={list(ds.data_vars)}')

    data = np.asarray(ds[data_name]).astype(float)

    # If coordinate was not found by name, use the data variable's first dimension coordinate.
    if coord_name is None:
        dim = ds[data_name].dims[0]
        if dim in ds.variables and ds[dim].ndim == 1 and np.issubdtype(ds[dim].dtype, np.number):
            coord_name = dim
    if coord_name is None:
        # Fall back to any numeric 1D variable with same length and not the data variable.
        for name, da in _numeric_1d_vars(ds):
            if name != data_name and da.size == data.size:
                coord_name = name
                break
    if coord_name is None:
        raise RuntimeError(f'Could not infer normalized k coordinate in {path}; variables={list(ds.variables)}')

    k = np.asarray(ds[coord_name]).astype(float)
    if k.size != data.size:
        raise RuntimeError(f'Coordinate/data length mismatch in {path}: {coord_name}={k.size}, {data_name}={data.size}')

    finite = np.isfinite(k) & np.isfinite(data) & (data > 0)
    k = k[finite]
    data = data[finite]
    order = np.argsort(k)
    k = k[order]
    data = data[order]
    print('selected:', {'coord': coord_name, 'data': data_name, 'n': len(k), 'k_min': float(k.min()), 'k_max': float(k.max()), 'I_min': float(data.min()), 'I_max': float(data.max())})
    ds.close()
    return k, data, coord_name, data_name


def main():
    curves = []
    k, I, c, d = infer_curve(ONE_D)
    curves.append(('1D reference', k, I, str(ONE_D), c, d))
    for path in TWO_D:
        k, I, c, d = infer_curve(path)
        m = re.search(r'K=([^,]+),ND_a0=([^,]+),L=([^/]+)', str(path))
        if m:
            label = target_radius_label(m.group(1))
        else:
            label = '2D ' + path.parent.name
        curves.append((label, k, I, str(path), c, d))

    fig, ax = plt.subplots(figsize=(9.5, 3.8))
    fig.subplots_adjust(left=.12,right=.97,top=.97,bottom=.20)
    colors = ['black','#0072B2','#E69F00','#009E73','#CC79A7']  # 1D, flat, R500, R200, R125
    for idx, (label, k, I, path, c, d) in enumerate(curves):
        ax.semilogy(k, I, lw=2.0 if idx == 0 else 1.7, color=colors[idx % len(colors)], label=label)
    ax.set_xlim(0.5, 30.0)
    ax.set_ylim(1e-8, 1.0)
    ax.set_xlabel(r'$f/f(0)$')
    ax.set_ylabel(r'$I(f)$')
    ax.grid(True, which='both', alpha=0.25)
    handles,labels=ax.get_legend_handles_labels()
    order=[1,2,3,4,0]
    legend=ax.legend([handles[i] for i in order],[labels[i] for i in order],
                     loc='upper right',ncol=1,frameon=True,framealpha=.95)
    panel_a=ax.text(.12,.96,'(a)',transform=ax.transAxes,ha='left',va='top',fontweight='bold')
    fig.canvas.draw();rr=fig.canvas.get_renderer();lb=legend.get_window_extent(rr)
    assert ax.bbox.contains(lb.x0,lb.y0) and ax.bbox.contains(lb.x1,lb.y1)
    for line in ax.lines:
        pts=ax.transData.transform(np.c_[line.get_xdata(),line.get_ydata()])
        assert not np.any((pts[:,0]>=lb.x0)&(pts[:,0]<=lb.x1)&(pts[:,1]>=lb.y0)&(pts[:,1]<=lb.y1)),'Legend covers spectrum'
    assert fig.bbox.contains(lb.x0,lb.y0) and fig.bbox.contains(lb.x1,lb.y1)
    assert ax.get_title()=='' and fig._suptitle is None
    pb=panel_a.get_window_extent(rr)
    for line in ax.lines:
        pts=ax.transData.transform(np.c_[line.get_xdata(),line.get_ydata()])
        assert not np.any((pts[:,0]>=pb.x0)&(pts[:,0]<=pb.x1)&(pts[:,1]>=pb.y0)&(pts[:,1]<=pb.y1)),'Panel label covers spectrum'
    payload={'xlim':list(ax.get_xlim()),'ylim':list(ax.get_ylim()),'yscale':ax.get_yscale(),
             'xlabel':ax.get_xlabel(),'ylabel':ax.get_ylabel(),'title':'',
             'legend':[t.get_text() for t in legend.get_texts()],
             'curves':[dict(label=l,k=k.tolist(),I=I.tolist(),source=p,coord_var=c,data_var=d,color=colors[i],source_sha256=hashlib.sha256(Path(p).read_bytes()).hexdigest()) for i,(l,k,I,p,c,d) in enumerate(curves)]}
    (OUT_DIR/'spectrum_payload.json').write_text(json.dumps(payload,indent=2)+'\n')

    png = OUT_DIR / 'reflection_spectrum_a20_target_R.png'
    pdf = OUT_DIR / 'reflection_spectrum_a20_target_R.pdf'
    csv = OUT_DIR / 'reflection_spectrum_a20_target_R_long.csv'
    fig.savefig(png, dpi=220)
    fig.savefig(pdf)
    plt.show()
    plt.close(fig)

    with csv.open('w', encoding='utf-8',newline='') as f:
        writer=csvlib.writer(f)
        writer.writerow(['label','k_norm','I_norm','source_path','coord_var','data_var'])
        for label,k,I,path,c,d in curves:
            for kk,ii in zip(k,I):writer.writerow([label,f'{kk:.16e}',f'{ii:.16e}',path,c,d])

    print('\nOUTPUTS')
    print(png)
    print(pdf)
    print(csv)
    print('curve_count=', len(curves))


if __name__ == '__main__':
    main()
