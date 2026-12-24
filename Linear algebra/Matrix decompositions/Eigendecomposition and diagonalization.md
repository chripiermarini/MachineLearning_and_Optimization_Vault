Tags:
- #matrix-decomposition 

Matrix decomposition is a very important technique to compute a *diagonal matrix* similar to another matrix $A$. First, we are going to define the properties of a diagonal matrix:

- **A diagonal matrix $D$ is a matrix where all the non-diagonal values are zero**. 
- This leads to a fast computation of the determinant (product of the diagonal elements).
- $D^k$ is computed as the diagonal matrix where all the values in the diagonal are $d_{ij}^k$ .
- $D^{-1}$ is the inverse matrix, and it can be computed (if all the diagonal values are non-zero) as a the same matrix where the diagonal values are reciprocal of its diagonal elements.

Now, recall that two matrices $A$ and $D$ are similar if and only if it exists another invertible matrix $P$ such that $D = P^{-1}AP$. Specifically, we say that $A \in R^{n \times n}$ is *diagonalizable* if and only if it does exist the matrix $P$ and $D$ is diagonal. 

This is very important: by diagonalising, we can find a way to express the same linear mapping of $A$, but in another basis, which is composed by the eigenvectors of $A$.

# Properties of eigendecomposition

Consider $A \in R^{n \times n}$, let $\lambda_1, \dots \lambda_n$ be a set of scalars and let $p_1 \dots, p_n$ be a set of vectors in $R^n$. We then define a diagonal matrix $D$ where each value in the $i$-th row of the diagonal is $\lambda_i$. Then we can show that

$$
AP = PD
$$
if and only if $\lambda_1, \dots, \lambda_n$ are the eigenvalues of $A$ and the columns of P $p_1, \dots p_n$ are the corresponding eigenvectors of A. 

We can see this statement holds since

$$
AP = [Ap_1, \dots, Ap_n], \\
PD = [\lambda_1p_1, \dots \lambda_np_n].
$$
And for this to hold, then we know that $Ap_i = \lambda_i p_i, \text{ } \forall i = 1, \dots, n$. Hence, the columns of $P$ must be eigenvectors of A. 

The definition of P requires the $P$ to be invertible, and hence it must be full rank. This means that all the eigenvectors of A must be linearly independent, i.e. $p_i$ must form a basis in $R^{n \times n}$. 

Hence, the *eigendecomposition* $A = PDP^{-1}$ can be done if and only if the eigenvectors of A form a basis of $R^n$ and the values of $D$ are the eigenvalues. 

From the *spectral theorem* (see [Eigenvalues and eigenvectors](Eigenvalues%20and%20eigenvectors.md)), we know that the eigenvectors of a symmetric matrix always form a basis of the corresponding vector space, and hence a symmetric matrix is **always diagonalisable**. 

Some useful properties then hold:

- Given an eigendecomposition $AP = PD$, the determinant of the matrix A is equal to the determinant of the matrix $D$. In fact:

$$
\det(A) = \det(P^{-1})\det(D)\det(P) = \det(D) = \prod_{i = 1}^{n}\lambda_i
$$

Related topics:

- [Eigenvalues and eigenvectors](Eigenvalues%20and%20eigenvectors.md)
- [Determinant and trace](Determinant%20and%20trace.md)
- [Basis of a vector space](../Vector%20spaces%20and%20matrices/Basis%20of%20a%20vector%20space.md)
- [Singular Value Decomposition](Singular%20Value%20Decomposition.md)
