# Polarization tomography: geometric capacity, rank and minimum reorientation

H. Hamam · v1.0.0 · MIT

For unresolved distinct clicks, invariant operator ranks at N = M − 3 are 17, 44, 157 and 769 for the octahedron, cube, icosahedron and dodecahedron. Exact incidence enumeration and modular product evaluation independently check the ranks. Free reorientation requires 2, 3, 7 and 14 changes respectively. The search gives zero-based indices and explicit rotated directions. The printed six-port calibration gives rank 20 with condition number 56.63.

## Reproduce

Use Python 3.12 in a fresh virtual environment. Run the following commands in this folder.

```sh
python -m pip install -r requirements.txt
python validate.py
```

Alternatively, open Polarization_Tomography_Rank.ipynb in a Jupyter kernel with the same dependencies and run all cells in order. Allow several minutes for the larger matrices. No network connection or external data are required after installation. The notebook includes recorded output. The last cell saves validation.json alongside Fig1.pdf in outputs/Polarization_Tomography_Rank/. Compare with reference.json using tolerances for floating-point quantities. The script checks the key ranks. Numerical conditioning depends on the basis and weights. All examples use synthetic designs or printed numbers. No experimental counts are inferred.

## Inputs and scope

K. Wang et al., Science 361, 1104 (2018), https://arxiv.org/abs/1804.03494 (Eq. S22). The ideal two-guide model is motivated by K. Wang et al., Optica 6, 41 (2019), https://doi.org/10.6084/m9.figshare.7411625.v2 . The simulation samples a single projector period. The string Infinity denotes a singular map.
