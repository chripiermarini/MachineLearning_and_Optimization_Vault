Tags:
- #linear-algebra 
- #matrix-analysis 

Consider a linear mapping defined by a matrix $A \in R^{n \times m}$ such that $\phi: V \rightarrow W$. We can deifne the two important and related concepts:

1) The **kernel** or *null space* of the linear mapping is the set of all vectors such that $\phi(x) = 0$. Hence, we can define formally as $Ker(\phi) = \phi^{-1}(0) =\lbrace x \in V: Ax =0\rbrace$.
2) The **image** or *range* of the linear mapping is the set of all the vectors of W such that it does exist at least a vector in V which maps onto each one in W. Formally, we define it as $Im(\phi) = \phi(V) = \lbrace x \in W: \exists y \in V: \phi(y) = x\rbrace.$ 

There are a few important properties related to images and kernels:

1) The null space is *never empty*, as if $\phi$ is a linear mapping then $0 \in Ker(\phi)$ always holds. 
2) We know that $Im(\phi) \subseteq W$ and $Ker(\phi) \subseteq V$.
3) The linear mapping $\phi$ is injective if and only if $Ker(\phi) = 0$.

Neat detail: the *image* of a linear mapping is the span of all the columns of the matrix A of the mapping, while its basis is composed only by its linearly independent columns.

# Null space and column space

The image is the span of the columns of $A$, also called the *column space*, and the column space is a subspace of $\mathbb{R}^m$. Hence, it is straightforward to see that $dim(Im(\phi)) = rk(A)$. So, here we consider the 'height'.

On the other side, the Kernel is actually a subspace of $R^{n}$, hence considering the 'width' of the matrix. 

# Fundamental theorem of linear mappings

After we defined the concepts of kernel and images, we can now explain the rank-nullity theorem, also known as *fundamental theorem of linear mappings*.

Consider the mapping $\phi: V \rightarrow W$, defined by the matrix $A \in R^{m \times n}$. Then the following holds:

$$
dim(Ker(\phi)) = dim(V) - dim(Im(\phi))
$$

Related topics:

- [Rank (Matrices)](Rank%20%28Matrices%29.md)
- [Matrices](Matrices.md)
- [Affine subspace](Affine%20subspace.md)
- [Orthogonal complement](../Analytic%20geometry/Orthogonal%20complement.md)
