Tags:
- #linear-algebra 
- #analytic-geometry 

Norms are important functions in analytic geometry, which assign **the length to each vector** of a vector space $V$. There exist multiple norm functions, yet they all share the same properties and are formally defined in the same way:
$$\Vert\cdot\Vert: V \rightarrow \mathbb{R},\quad x \mapsto \Vert x\Vert$$
For each $\lambda \in \mathbb{R}$ and $\forall x, y \in V$, the following properties hold:

1. *Absolutely homogeneous*, hence $\Vert\lambda x\Vert = |\lambda|\cdot \Vert x\Vert$;
2. *Positive definite*, hence $\Vert x\Vert \geq 0 \ \ \forall x \in V$ and $\Vert x\Vert = 0 \iff x=0$;
3. *Triangle inequality*, hence $\Vert x + y\Vert \leq \Vert x\Vert + \Vert y\Vert$.

#### Frequently used vector norms

Consider a vector $x \in \mathbb{R}^{n}$. Then, we define the following norms:

1. Euclidean norm, $\Vert x\Vert_2 = \sqrt{\sum_{i = 1}^{n}x_i^2} = \sqrt{x^Tx}$. It is also called $\ell_2$ norm.
2. Manhattan norm, $\Vert x\Vert_1 = \sum_{i =1}^{n}|x_i|$. It is also called $\ell_1$ norm.
3. Chebyshev norm, $\Vert x\Vert_\infty = \max_{i}|x_i|$. It is also called max norm.

#### Frequently used matrix norms

Matrices $\mathbb{R}^{m\times n}$ form a vector space too, so matrix norms satisfy the same three properties. However, the same notation $\Vert\cdot\Vert_p$ means something different than for vectors, and matrix norms are usually also compatible with the matrix product.

Consider a matrix $A \in \mathbb{R}^{m \times n}$. Then, we have the following norms:

1. Induced norms, for $p \in [1,\infty]$,
$$\Vert A\Vert_p = \max_{x \neq 0}\frac{\Vert Ax\Vert_p}{\Vert x\Vert_p}$$
   Special cases:
   * $\Vert A\Vert_1 = \max_j \sum_i |a_{ij}|$ (maximum absolute column sum);
   * $\Vert A\Vert_\infty = \max_i \sum_j |a_{ij}|$ (maximum absolute row sum);
   * $\Vert A\Vert_2 = \sigma_{\max}(A)$ (largest singular value).
2. Frobenius norm, which is the Euclidean norm of the vectorized matrix:
$$\Vert A\Vert_F = \sqrt{\sum_{i,j} a_{ij}^2} = \sqrt{\operatorname{tr}(A^TA)}$$
   It is **not** the induced 2-norm: $\Vert A\Vert_2 \le \Vert A\Vert_F$.

Induced norms and the Frobenius norm are submultiplicative: $\Vert AB\Vert \le \Vert A\Vert\ \Vert B\Vert$.

Related topics:

- [Inner product](Inner%20product.md)
- [Distances and angles](Distances%20and%20angles.md)
- [Vectors and vectorial space](../Vector%20spaces%20and%20matrices/Vectors%20and%20vectorial%20space.md)
- [Singular Value Decomposition](../Matrix%20decompositions/Singular%20Value%20Decomposition.md)
