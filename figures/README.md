# Figures from the paper

[Gromov-type distances in Euclidean spaces](../README.md) · Facundo Mémoli and Tom Needham

## Distance to a point

<p align="center">
  <img src="01-simplices.png" width="640" alt="A segment, equilateral triangle and regular tetrahedron with their circumcenters in green.">
</p>

**1. Regular simplices.** In each example, the distance between any two vertices is one. The Gromov–Hausdorff distance from the vertex set to a point is always $1/2$, but the smallest enclosing Euclidean ball has radius $1/2$, $\sqrt{3}/3$ or $\sqrt{3/8}$, respectively.

<p align="center">
  <img src="02-triangle-to-tripod.png" width="640" alt="An equilateral triangle drawn in the Euclidean plane, in negative curvature and as a tripod.">
</p>

**2. From a triangle to a tripod.** In the tree on the right, the branch point is at distance $1/2$ from every vertex. The tripod realizes the same three pairwise distances as the original triangle.

## Why the square root appears

<p align="center">
  <img src="03-three-points.png" width="670" alt="Three collinear green points and three red points forming a shallow triangle.">
</p>

**3. Three points.** Moving the middle point a small distance perpendicular to the line changes its distances to the endpoints only to second order. The error of the best rigid alignment is already of first order.

<p align="center">
  <img src="04-segment-and-broken-line.png" width="790" alt="A segment, a broken line of height square root of epsilon and their optimal vertical alignment.">
</p>

**4. A connected example.** The same phenomenon persists for two curves. Translating the broken line down by half its height gives the optimal Hausdorff distance $\sqrt{\varepsilon}/2$.

## When the ambient dimension matters

<p align="center">
  <img src="05-planar-counterexample.png" width="650" alt="Two labeled planar configurations and the three-point clusters replacing each labeled point.">
</p>

**5. A planar counterexample.** The [verification script](../experiments/verify_core_lower_bound.py) treats the four labeled pairs in the top row. In the bottom row each filled point is the center of a horizontal three-point cluster. The offsets are drawn schematically, not to scale. [Reproduce the bound](../README.md#reproduce-the-verification).

## Adding probability measures

<p align="center">
  <img src="06-two-point-measures.png" width="580" alt="Two points at unit distance with equal masses on the left and masses one quarter and three quarters on the right.">
</p>

**6. Same distances, different masses.** The underlying metric spaces are isometric, but no isometry preserves the measures. Disk area represents mass.

<p align="center">
  <img src="07-weighted-counterexample.png" width="800" alt="A weighted four-point example comparing an alignment in the plane with one in two perpendicular planes in three dimensions.">
</p>

**7. The role of the exponent.** For the displayed coupling, the planar alignment moves one point a distance of $2$. The placement in perpendicular planes moves two points a distance of $\sqrt{2}$ each. Each moved point has mass $\varepsilon$. The latter cost is smaller exactly when $p>2$. The planar alignment shown is illustrative; the paper proves a lower bound over all planar rigid motions.
