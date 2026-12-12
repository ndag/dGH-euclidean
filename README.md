# Gromov-type distances in Euclidean spaces

**Facundo Mémoli and Tom Needham**

[Verification script](experiments/verify_core_lower_bound.py) · [All seven figures](figures/README.md) · [How the bound is certified](#how-the-bound-is-certified)

Can two planar point sets be matched more closely if one of them can move out of the plane? **Yes.** For the two 12-point sets below, a placement in three dimensions gives Hausdorff distance at most $\sqrt{26}$. Every planar rigid motion, including a reflection, gives distance at least $5.31$.

<p align="center">
  <img src="figures/05-planar-counterexample.png" width="650" alt="The four labeled points in each planar set, above, and their extensions into four horizontal three-point clusters, below.">
</p>

**Figure 5.** The top row shows the four labeled pairs used in the computation. The bottom row is schematic: the horizontal offsets are 100, 1,000, 10,000 and 100,000. These different lengths force any sufficiently close planar match to respect the labels.

## Reproduce the verification

Run from the repository root with Python 3. The script uses only the standard library. All coordinates and parameters are included.

```sh
python3 experiments/verify_core_lower_bound.py
```

The script checks 16,000 orthogonal matrices using exact arithmetic. Each check identifies either two or three points that cannot fit in a disk of radius $5.315$.

| Orthogonal part | Matrices checked | Two points suffice | Three points used |
| :--- | ---: | ---: | ---: |
| Rotation | 8,000 | 8,000 | 0 |
| Reflection | 8,000 | 7,944 | 56 |

The last line should read:

```text
PASS: the planar labeled value is > 5.31 > sqrt(26).
```

## How the bound is certified

The script verifies the **labeled four-point lower bound** from Appendix A. The paper gives the geometric argument that transfers it to the two unlabeled 12-point sets.

For a fixed orthogonal matrix $Q$, the best translation is a center of the smallest disk containing the four points $x_i-Qy_i$. Thus the quantity to bound is

$$
R=\inf_{Q\in O(2),\ t\in\mathbb R^2}\max_{1\le i\le 4}\|x_i-Qy_i-t\|.
$$

1. **Cover both components of $O(2)$.** In each quadrant use the angles $2\arctan(k/2000)$ for $0\le k<2000$, with the appropriate quarter-turn added. Their sines and cosines are rational. Every angle lies within $1/2000$ radians of this mesh.
2. **Check the disks.** At each angle, either a pair has separation greater than twice the proposed radius, or a nonobtuse triangle has circumradius greater than that radius. Clearing denominators reduces both tests to integer comparisons.
3. **Control the angles between samples.** The optimal radius changes by at most $\max_i\|y_i\|=\sqrt{41}<7$ times the change in angle. Subtracting the largest possible error gives

$$
R>\frac{1063}{200}-\frac{7}{2000}=5.3115>5.31>\sqrt{26}.
$$

The remaining [figures from the paper](figures/README.md) illustrate the comparisons for Euclidean sets and for spaces equipped with probability measures.
