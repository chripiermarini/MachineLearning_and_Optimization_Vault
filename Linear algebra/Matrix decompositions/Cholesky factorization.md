Tags:
- #matrix-decomposition 

Cholesky factorization is an important tool in numerical linear algebra and matrix decomposition, which *allows to factorise any symmetric positive definite matrix* $A \in R^{n \times n}$ into $A = L L ^T$ , where $L$ is a *lower triangular matrix* with diagonal positive values.
A lower-triangular matrix has all its values above the diagonal is 0. $L$ is called **Cholesky factor** of A, and it is unique.

$$
\begin{equation}
\begin{bmatrix}
a_{11} & \cdots & a_{1n} \\
\vdots & \ddots & \vdots \\
a_{n1} & \cdots & a_{nn}
\end{bmatrix}
=
\begin{bmatrix}
l_{11} & \cdots & 0 \\
\vdots & \ddots & \vdots \\
l_{n1} & \cdots & l_{nn}
\end{bmatrix}
\begin{bmatrix}
l_{11} & \cdots & l_{n1} \\
\vdots & \ddots & \vdots \\
0 & \cdots & l_{nn}
\end{bmatrix}.
\end{equation}
$$

Cholesky factorization can be extremely useful in machine learning: covariance matrices are positive definite and symmetric, and the factorization can be used to generate samples from a Gaussian distribution. Furthermore, Cholesky factorization can be exploited to compute the determinant of a matrix very efficiently: 

given $A \in R^{n \times n}$ positive definite and symmetric, I can compute $L$. Hence, the following holds:

$$
\det(A) = \det(LL^T) = \det(L) \det(L^T) = \det(L)^2.
$$
Since the determinant of a lower triangular matrix is just the multiplication of the diagonal values, the computation is trivial.

Related topics:

- [Matrices](../Vector%20spaces%20and%20matrices/Matrices.md)
- [Determinant and trace](Determinant%20and%20trace.md)
- [Eigendecomposition and diagonalization](Eigendecomposition%20and%20diagonalization.md)
