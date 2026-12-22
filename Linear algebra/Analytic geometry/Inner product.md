Tags:
- #linear-algebra 
- #analytic-geometry 

Inner products are particular types of operations involving two vectors in a vector space. Specifically, inner products are *bilinear*, *positive definite* and *symmetric mappings*. 

Formally, consider the bilinear mapping $\Omega : V \times V \rightarrow \mathbb{R}$. The above properties may be defined as follows:

1) *Bilinear* means that the mapping takes two arguments, and the mapping is linear with respect to both.
2) *Symmetric* means that the order of the arguments does not change the result, i.e. $\Omega(x,y) = \Omega(y,x)$. 
3) *Positive definite* means that $\forall x \in V \setminus \{0\}: \Omega(x,x) > 0$, and $\Omega(0,0) = 0$. If we had $\geq$, then it is positive semidefinite.

Inner products benefit from all the above properties. They are usually defined in the literature using $<\cdot,\cdot>$. A special and well known inner product is the *dot product*.

# Matrix-defined inner product

It is possible to prove that an inner product can be defined using a symmetric, positive definite matrix $A$. The idea is simple:

Consider a vector space $V$ and two vectors $x, y \in V$. Let's consider an ordered basis $B = \{b_1, \dots,b_n\}$ of $V$. Both x and y can be defined as linear combinations of the vectors in the ordered basis.

Due to the properties of the inner product, we can define the following equation:

$$
\langle \boldsymbol{x}, \boldsymbol{y} \rangle
= \left\langle \sum_{i=1}^{n} \psi_i \boldsymbol{b}_i,\ \sum_{j=1}^{n} \lambda_j \boldsymbol{b}_j \right\rangle
= \sum_{i=1}^{n} \sum_{j=1}^{n} \psi_i \langle \boldsymbol{b}_i, \boldsymbol{b}_j \rangle \lambda_j
= \hat{\boldsymbol{x}}^\top \boldsymbol{A} \hat{\boldsymbol{y}}
\tag{3.10}
$$
Hence, this explains an important theorem of inner products, for which we know that **a bilinear mapping is a linear product if and only if there exist a matrix $A$ positive definite, symmetric such that the above equation holds**.

# How are inner products related to [[Norms]]?

By the fact that multiple norms are *induced* by inner products. As an example, the Euclidean norm is induced by the dot product (the Manhattan norm, instead, is not induced by any inner product):

$$
\|x\| = \sqrt{<x,x>}
$$
# Cauchy-Schwarz inequality

A last important property related to inner products is the *Cauchy-Schwarz inequality*. Such inequality states the following:

$$
\|<x,y>\|\leq \|x\| \cdot\|y\|.
$$

Related topics:

- [[Norms]]
- [[Distances and angles]]
- [[Matrices]]
- [[Basis of a vector space]]
