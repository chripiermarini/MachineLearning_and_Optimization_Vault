Tags:
- #linear-algebra 
- #analytic-geometry 

Inner products are particular types of operations involving two vectors in a vector space. Specifically, inner products are *bilinear*, *positive definite* and *symmetric mappings*. 

Formally, consider the bilinear mapping $\Omega : V \times V \rightarrow \mathbb{R}$. The above properties may be defined as follows:

1) *Bilinear* means that the mapping takes two arguments, and the mapping is linear with respect to both.
2) *Symmetric* means that the order of the arguments does not change the result, i.e. $\Omega(x,y) = \Omega(y,x)$. 
3) *Positive definite* means that $\forall x \in V \setminus \lbrace0\rbrace: \Omega(x,x) \gt 0$, and $\Omega(0,0) = 0$. If we had $\geq$, then it is positive semidefinite.

Inner products benefit from all the above properties. They are usually defined in the literature using $\langle \cdot,\cdot \rangle$. A special and well known inner product is the *dot product*.

# Matrix-defined inner product

It is possible to prove that an inner product can be defined using a symmetric, positive definite matrix $A$. The idea is simple:

Consider a vector space $V$ and two vectors $x, y \in V$. Let's consider an ordered basis $B = \lbrace b_1, \dots,b_n\rbrace$ of $V$. Both x and y can be defined as linear combinations of the vectors in the ordered basis.

Due to the properties of the inner product, we can define the following equation:

$$
\langle \boldsymbol{x}, \boldsymbol{y} \rangle
= \left\langle \sum _{i=1}^{n} \psi _i \boldsymbol{b} _i,\ \sum _{j=1}^{n} \lambda _j \boldsymbol{b} _j \right\rangle
= \sum _{i=1}^{n} \sum _{j=1}^{n} \psi _i \langle \boldsymbol{b} _i, \boldsymbol{b} _j \rangle \lambda _j
= \hat{\boldsymbol{x}}^\top \boldsymbol{A} \hat{\boldsymbol{y}}
\tag{3.10}
$$

Hence, this explains an important theorem of inner products, for which we know that **a bilinear mapping is a linear product if and only if there exist a matrix $A$ positive definite, symmetric such that the above equation holds**.

# How are inner products related to [Norms](Norms.md)?

By the fact that multiple norms are *induced* by inner products. As an example, the Euclidean norm is induced by the dot product (the Manhattan norm, instead, is not induced by any inner product):

$$
\Vert x\Vert = \sqrt{\langle x,x \rangle}
$$

# Cauchy-Schwarz inequality

A last important property related to inner products is the *Cauchy-Schwarz inequality*. Such inequality states the following:

$$
\Vert\langle x,y \rangle\Vert\leq \Vert x\Vert \cdot\Vert y\Vert.
$$

Related topics:

- [Norms](Norms.md)
- [Distances and angles](Distances%20and%20angles.md)
- [Matrices](../Vector%20spaces%20and%20matrices/Matrices.md)
- [Basis of a vector space](../Vector%20spaces%20and%20matrices/Basis%20of%20a%20vector%20space.md)
- [Projections](Projections.md)
- [Cholesky factorization](../Matrix%20decompositions/Cholesky%20factorization.md)
