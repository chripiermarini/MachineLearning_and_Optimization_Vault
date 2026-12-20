Tags:
- #linear-algebra 
- #analytic-geometry 

Norms are important functions in analytic geometry, which assign **the length to each vector** of a vector space $V$. There exist multiple norm functions, yet they all share the same properties and are formally defined in the same way:
$$\|\cdot\|: V \rightarrow \mathbb{R},\quad x \mapsto \|x\|$$
For each $\lambda \in \mathbb{R}$ and $\forall x, y \in V$, the following properties hold:

1. *Absolutely homogeneous*, hence $\|\lambda x\| = |\lambda|\cdot \|x\|$;
2. *Positive definite*, hence $\|x\| \geq 0 \ \ \forall x \in V$ and $\|x\| = 0 \iff x=0$;
3. *Triangle inequality*, hence $\|x + y\| \leq \|x\| + \|y\|$.

#### Frequently used vector norms

Consider a vector $x \in \mathbb{R}^{n}$. Then, we define the following norms:

1. Euclidean norm, $\|x\|_2 = \sqrt{\sum_{i = 1}^{n}x_i^2} = \sqrt{x^Tx}$. It is also called $\ell_2$ norm.
2. Manhattan norm, $\|x\|_1 = \sum_{i =1}^{n}|x_i|$. It is also called $\ell_1$ norm.
3. Chebyshev norm, $\|x\|_\infty = \max_{i}|x_i|$. It is also called max norm.

#### Frequently used matrix norms

Matrices $\mathbb{R}^{m\times n}$ form a vector space too, so matrix norms satisfy the same three properties. However, the same notation $\|\cdot\|_p$ means something different than for vectors, and matrix norms are usually also compatible with the matrix product.

Consider a matrix $A \in \mathbb{R}^{m \times n}$. Then, we have the following norms:

1. Induced norms, for $p \in [1,\infty]$,
$$\|A\|_p = \max_{x \neq 0}\frac{\|Ax\|_p}{\|x\|_p}$$
   Special cases:
   * $\|A\|_1 = \max_j \sum_i |a_{ij}|$ (maximum absolute column sum);
   * $\|A\|_\infty = \max_i \sum_j |a_{ij}|$ (maximum absolute row sum);
   * $\|A\|_2 = \sigma_{\max}(A)$ (largest singular value).
2. Frobenius norm, which is the Euclidean norm of the vectorized matrix:
$$\|A\|_F = \sqrt{\sum_{i,j} a_{ij}^2} = \sqrt{\operatorname{tr}(A^TA)}$$
   It is **not** the induced 2-norm: $\|A\|_2 \le \|A\|_F$.

Induced norms and the Frobenius norm are submultiplicative: $\|AB\| \le \|A\|\,\|B\|$.

Related topics:

- [[Inner product]]
- [[Distances and angles]]
- [[Vectors and vectorial space]]
