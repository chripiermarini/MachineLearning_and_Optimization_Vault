Tags:
- #analytic-geometry 
Consider a vector space $V$ of dimension $D$, and now we consider a vector subspace $U \subseteq V$ of dimension $M$. Hence, we can define $U^{\perp}$  as the $D - M$ dimensional space in $V$, where all the the vectors in such space are orthogonal with all the vectors in $U$.

In practice, this means that any vector $x \in V$ can be defined as linear combination of the vectors in $U$ and the vectors in $U^{\perp}$:

$$
x = \sum_{i=1}^{\Vert U\Vert}\lambda_ib_i + \sum_{j=1}^{\Vert U^{\perp}\Vert}\mu_jb^{\perp}_j
$$

In general, we can also define the concepts of *normal vectors* w.r.t another vectors space/subspace, meaning a vector which is orthogonal w.r.t all the vectors of such space.

Related topics:

- [Inner product](Inner%20product.md)
- [Orthonormal basis](Orthonormal%20basis.md)
- [Projections](Projections.md)
- [Image and kernel of matrices](../Vector%20spaces%20and%20matrices/Image%20and%20kernel%20of%20matrices.md)
