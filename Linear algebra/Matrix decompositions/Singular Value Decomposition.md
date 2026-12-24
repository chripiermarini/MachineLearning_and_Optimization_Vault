Tags:
- #matrix-decomposition 

The Singular Value Decomposition is a central factorization technique in linear algebra. its importance comes from three main facts:

- It can be computed for all matrices $A$, not just squared ones;
- It always exists;
- It quantifies the change between the underlying geometry of the two vector space which are tied by the linear mappings defined by $A:V \rightarrow W$.

# Theorem

Consider a rectangular matrix $A \in R^{m \times n}$, where its rank is $r \in [0, \min(m,n)]$. The SVD is a decomposition of the following form

![Screenshot 2026-12-24 alle 14.59.57](../../Pictures/Screenshot%202026-12-24%20alle%2014.59.57.png)

where, both the matrices $U$ and $V$ are orthogonal. The dimensions are different: the dimension of $U$ (left) is $m$, and for $V$ is $n$. We will refer as their columns as $u_i$, where $i = 1, \dots, m$ and $v_j$ where $j = 1, \dots, n$. Furthermore, the matrix $\Sigma \in R^{m \times n}$ is sparse: the only non-zero values are the ones in the pseudo-diagonal, i.e. $\Sigma_{i,i} = \sigma_{i} \geq 0$. 

The diagonal entries $\sigma_i$ of the central matrix are called *singular values*. The $u_i$ vectors are the *left-singular vectors*, while the $v_j$ vectors are the *right-singular vectors*. By convention, the singular values are ordered, i.e. $\sigma_1 \geq \sigma_2 \geq \dots \geq \sigma_r \geq 0$. The central matrix is unique, and it contains a diagonal submatrix, where its dimensions are basically $R^{r \times r}$, with $r \in \min(m,n)$. 

# Construction

First of all, please notice a similarity with matrix diagonalisation (introduced in [Eigendecomposition and diagonalization](Eigendecomposition%20and%20diagonalization.md)). For symmetric positive definite matrices, we can show that

$$
A = PDP^{-1} \rightarrow U\Sigma V^T, \text{ hence } P = U = V \text{ and } \Sigma = D.
$$
Hence, diagonalisation and SVD in this scenario coincide. 

Assume this does not hold. The $u_i$ vectors compose an orthonormal base of $R^m$ (the codomain), while the $v_j$ vectors provide an orthonormal base of $R^n$ (the domain).

To build the factorization matrices, we would need to use multiple theoretical results from matrix analysis.

First, recall that for any given matrix $A \in R^{m \times n}$, then we have $S = A^TA$ symmetric and positive semidefinite. Hence, we can diagonalise the matrix $S$. This leads to 

$$
S = A^T A = PDP^T.
$$
Assume that the SVD of $A$ exists and hence $A = U\Sigma V^T$. From the above equation we have

$$
PDP^T = A^TA = (U\Sigma V^T)^T U\Sigma V^T = V\Sigma^T U^T U \Sigma V^T = V(\Sigma^T\Sigma)V^T
$$
This means that the eigenvectors of the matrix $A^TA$ (which compose an orthonormal basis) are actually the right-singular vectors of the matrix A, and the eigenvalues of the matrix $A^TA$ are the squared singular values $\lambda_i = \sigma_i^2$.

We have then defined two of the three matrices of the decomposition. We now have to build the $U$ matrix, composed by the left-singular vectors.

To do so, recall that 

$$
AV = U\Sigma,
$$
where we recall that $V^{-1} = V^T$ since the vectors compose an orthonormal basis. For each row, then, we have

$$
Av_i = \sigma_i u_i,
$$

and hence 
$$ 
u_i = \frac{Av_i}{\sigma_i} = \frac{Av_i}{\sqrt{\lambda_i}} = \frac{Av_i}{\|Av_i\|}.
$$
The vectors of $v_i$ are orthonormal 'by construction', meaning that they are built using eigendecomposition of a positive semidefinite and symmetric matrix. The vectors of $u_i$  are orthonormal, because the following results occur:

$$
u_i^T u_i = \frac{(Av_i)^T(Av_i)}{\sigma_i^2} = \frac{v_i^T A^TA v_i}{\sigma_i^2} = \frac{\lambda_i v_i^T v_i}{\sigma_i^2} = 1 \\
\\
u_i^T u_j = \frac{v_i^T A^TA v_j}{\sigma_i\sigma_j} = \frac{\lambda_j v_i^T v_j}{\sigma_i\sigma_j} = 0, \quad i \neq j.
$$
Of course, $\sigma_i > 0$ for all $i \leq r = rk(A)$.

# Low rank approximation

The SVD splits $A$ into rank-1 layers, ordered by importance, where the higher singular values are usually associated with layers of higher importance. Keeping the first $k$ gives the best rank-$k$ approximation.

For $A \in \mathbb{R}^{m \times n}$ with $\operatorname{rk}(A) = r$ and SVD $A = U \Sigma V^\top$, define

$$A_i := u_i v_i^\top \in \mathbb{R}^{m \times n}, \qquad i = 1, \dots, r$$

Each $A_i$ has rank 1, since for any $x$

$$(u_i v_i^\top)\, x = u_i \, (v_i^\top x)$$

is a multiple of $u_i$, and $A_i v_i = u_i \neq 0$. Moreover, $\|A_i\|_2 = 1$.

The SVD can be computed as a sum of the rank-1 matrices. In fact, we can have:

$$A = \sum_{i=1}^{r} \sigma_i u_i v_i^\top = \sum_{i=1}^{r} \sigma_i A_i, \qquad \sigma_1 \geq \sigma_2 \geq \dots \geq \sigma_r > 0$$

This is computation is **exact**. It means that we just need the first $r=rk(A)$ columns in order to have the full matrix $A$.

# Rank-$k$ approximation

For $k < r$:

$$A^{(k)} := \sum_{i=1}^{k} \sigma_i u_i v_i^\top, \qquad \operatorname{rk}(A^{(k)}) = k$$

Storage: $k(m + n + 1)$ numbers instead of $mn$. We basically take only the first $k$ values to approximate the matrix $A$. Of course, we need to estimate the error introduced by this approximation. Before doing that, we introduce the notion of **Spectral norm**:

$$\|A\|_2 := \max_{x \neq 0} \frac{\|Ax\|_2}{\|x\|_2} = \sigma_1$$

# The eckart-Young theorem

$$A^{(k)} \in \arg\min_{\operatorname{rk}(B) \leq k} \|A - B\|_2, \qquad \|A - A^{(k)}\|_2 = \sigma_{k+1}$$

**Error value.** The residual is itself an SVD whose largest singular value is $\sigma_{k+1}$:

$$A - A^{(k)} = \sum_{i=k+1}^{r} \sigma_i u_i v_i^\top$$

**Optimality.** Let $\operatorname{rk}(B) \leq k$. Then

$$\dim \ker(B) \geq n - k, \qquad \dim \operatorname{span}(v_1, \dots, v_{k+1}) = k + 1$$

The dimensions add up to more than $n$, so there is a unit vector $x$ in both subspaces. Hence

$$\|A - B\|_2 \geq \|(A - B)x\|_2 = \|Ax\|_2 \geq \sigma_{k+1}$$

A small $\sigma_{k+1}$ means little is lost by truncating at $k$. General applications of this results are in  compression, noise filtering, regularization, PCA.

Related topics:

- [Eigendecomposition and diagonalization](Eigendecomposition%20and%20diagonalization.md)
- [Eigenvalues and eigenvectors](Eigenvalues%20and%20eigenvectors.md)
- [Orthonormal basis](../Analytic%20geometry/Orthonormal%20basis.md)
- [Rank (Matrices)](../Vector%20spaces%20and%20matrices/Rank%20%28Matrices%29.md)
- [Norms](../Analytic%20geometry/Norms.md)
