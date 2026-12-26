Tags:
- #linear-algebra
- #matrix-analysis 

Matrices play a vital role in linear algebra. They are widely used to represent systems of linear equations compactly, but they also represent linear functions. 

As a **general definition**, we define matrices in the following way: given $m,n \in \mathbb{N}$, a real-value $(m,n)$ matrix A is an $m \cdot n$ tuple of elements $a_{ij}, i = 1, \dots, n, j = 1, \dots m$ which is ordered according to the following scheme:

$$
\boldsymbol{A} =
\begin{bmatrix}
a_{11} & a_{12} & \cdots & a_{1n} \cr
a_{21} & a_{22} & \cdots & a_{2n} \cr
\vdots & \vdots &        & \vdots \cr
a_{m1} & a_{m2} & \cdots & a_{mn}
\end{bmatrix},
\quad a_{ij} \in \mathbb{R}\ .
$$

# Matrix operations

Matrix addition of $A,B \in R^{n \times m}$  entails that $C = A + B$ is a matrix $\in R^{n \times m}$ where the two matrices are summed up *element-wise*, hence $c_{ij} = a_{ij} + b_{ij}, \forall i \in n, j \in m$.

Matrix multiplication is different. *Element-wise* matrix multiplication exists (it is called *Hadamard product*), yet vectors and matrices are usually multiplied using the *dot product* technique. 

First, it is mandatory to check that, given two matrices $A \in R^{n \times m}$ and $B \in R^{m \times p}$, the second dimension of the first is equal to the first dimension of the second matrix. Then, the multiplication is done as follows:

$$
c_{ij} = \sum_{k = 1}^{m}a_{ik}b_{kj}.
$$

# Matrix properties

1) Associativity:

$$
\forall A \in R^{m \times n}, B^{n \times p}, C ^{p \times q} : (AB)C = A(BC)
$$

2) Distributivity:

$$
\begin{aligned}
&\forall A,B \in R^{m \times n}, C,D \in R^{m \times p} : \cr
&(A + B)C = AC + BC \cr
&A(C+D) = AC + AD
\end{aligned}
$$

3) Multiplication with Identity matrix $I$:

$$
\forall A \in R^{m\times n}:
AI_n = I_mA
$$
#### Attention

The identity matrix $I$ is, by definition, the matrix such that $AI = A$. This does not mean though that if $AB = B$, then $A= I$ necessarily. In fact, one can choose $B = 0$, and have $AB = B$ for any matrix $A$ for which $AB$ is defined.

# Inverse and Transpose

Given a matrix $A$, we define $B = A^{-1}$ the *inverse matrix* of $A$ if and only if $AB = I = BA$. If one can compute $A^{-1}$, the matrix $A$ is said to be *invertible*. Not all the matrix possess an inverse $A^{-1}$, and does matrices are called *singular*/*noninvertible*.

**Properties of inverse matrices**

$$
\begin{aligned}
&AA^{-1} = I = A^{-1}A\cr
&(AB)^{-1} = B^{-1}A^{-1} \cr
& (A + B)^{-1} \neq A^{-1} + B^{-1}
\end{aligned}
$$

On the other hand, given a matrix $A \in R^{n \times m}$, the matrix $B$ is the *transpose* of $A$ if and only if $a_{ij} = b_{ji}, \forall i = 1, \dots, n, j = 1, \dots m$. We define $B = A^T$. We define a matrix *symmetric* if $A^T = A$

Symmetric matrices benefit from a specific property, for which if $A$ and $B$ are two symmetric matrices, then $A + B$ is always symmetric.

**Properties of transpose matrices**

$$
\begin{aligned}
&(A^{T})^T = A\cr
&(AB)^{T} = B^{T}A^{T} \cr
& (A + B)^{T} = A^{T} + B^{T}
\end{aligned}
$$

Finally, one important property for symmetric and inverse matrices: $(A^{-1})^{T} = (A^{T})^{-1} = A^{-T}$.

# Final remarks

Computing transpose and inverse matrices appear all over mathematics. In general, if we had a linear system of equation, it is straightforward to compute the solution as 

$$
Ax=b \rightarrow x^*= A^{-1}b.
$$

Of course, to do that we would need $A$ to be invertible, which is often not the case. One can rely then on the *Moore-Penrose pseudo-inverse*, which is computed as follows:

$$
Ax= b \rightarrow (A^TA)x = A^Tb \rightarrow x^* = (A^TA)^{-1}A^Tb
$$

where the component before $b$ is actually the psuedo-inverse matrix.

# Positive definite

A symmetric matrix $A \in \mathbb{R}^{n \times n}$ is called **positive definite** if
$$x^\top A x \gt 0 \quad \forall x \in \mathbb{R}^n \setminus \lbrace0\rbrace,$$
and **positive semidefinite** if $x^\top A x \geq 0$ for all $x \in \mathbb{R}^n$. Equivalently, a symmetric matrix is positive definite if and only if all its eigenvalues are strictly positive (positive semidefinite if they are non-negative). 

Another practical criterion is Sylvester's: $A$ is positive definite if and only if all its leading principal minors are positive. 

For instance, the matrix

$$
A = \begin{bmatrix} 1 & -1 \cr -1 & 2 \end{bmatrix}
$$

is positive definite, since $x^\top A x = (x_1 - x_2)^2 + x_2^2$ vanishes only for $x = 0$. Symmetric positive definite matrices are exactly those that define an inner product through $\langle x, y \rangle = x^\top A y$. Moreover, for any matrix $A$, the matrix $A^\top A$ is always positive semidefinite, and it is positive definite (hence invertible) if and only if $A$ has full column rank.

Related topics:

- [Rank (Matrices)](Rank%20%28Matrices%29.md)
- [Image and kernel of matrices](Image%20and%20kernel%20of%20matrices.md)
- [Groups (Computer Science)](Groups%20%28Computer%20Science%29.md)
- [Determinant and trace](../Matrix%20decompositions/Determinant%20and%20trace.md)
- [Eigenvalues and eigenvectors](../Matrix%20decompositions/Eigenvalues%20and%20eigenvectors.md)
- [Cholesky factorization](../Matrix%20decompositions/Cholesky%20factorization.md)
