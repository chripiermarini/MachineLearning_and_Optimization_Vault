*Eigenvalues and eigenvectors* are very important concepts related to characterising a linear mapping, coming specifically from the transformation matrix that identifies that linear mapping itself. 

Consider a square matrix $A \in R^{n \times n}$. We say that $\lambda$ is an eigenvalue of A and $u \in R^n$ its corresponding eigenvector if and only if 

$$
Ax = \lambda x, \quad u \neq 0.
$$
The above equation is called *eigenvalue equation*.

Some preliminary results on eigenvalues and eigenvectors are the following:

- $rk(A - \lambda I) < n$.
- $\det(A - \lambda I) = 0$.

- We can define some properties on the direction of the eigenvectors. If $x$ is eigenvector of A, then, for $c \in R$ we have

$$
A(cx) = cA(x) = c\lambda x = \lambda (cx),
$$
which means that any multiple of an eigenvector is an eigenvector of $A$ (eigenvectors are non-unique). Specifically, the two vectors are said to be *collinear*, as they either point towards the same direction, or opposite. If they actually point towards the same direction, they are called *codirected*.

# How to compute eigenvectors

Related to the concepts of [Determinant and trace](Determinant%20and%20trace.md), eigenvalues are roots of the characteristic polynomial of a matrix $A$, hence they are roots of $p_A(\lambda) = \det(A - \lambda I) = 0$. We can define the *algebraic multiplicity* of an eigenvalue is the number of times that number has appeared as root of the characteristic polynomial.

E.g.
$$
(\lambda_1 - 2)^2(\lambda_2 - 1) = 0
$$
Eigenvalues are 2 and 1, where 2 has multiplicity 2 and 1 has 1.

# Eigenspace and eigenspectrum

Eigenvectors are a set of vectors, and hence they can span a subspace. Consider all the eigenvectors associated with an eigenvalue $\lambda$. They span a subset called *eigenspace* associated with $\lambda$, and hence $E_{\lambda} = \text{span}[eig_1, \dots eig_m]$. 

The dimensionality of the eigenspace is given by the number of linearly independent vectors which spans it. This value is also called *geometric multiplicity*. Given an eigenspace, any vector $x' \in E_{\lambda}$ is a solution of the linear system of equation $(A - \lambda I)x=0$. Hence, an eigenspace is also the *kernel* of $A - \lambda I$, i.e. if $x \in E_{\lambda}$ then $x \in \ker(A - \lambda I)$ .  

On the other side, the set of all the eigenvalues is called *eigenspectrum* or just *spectrum* of $A$.
#### Other properties

- A and $A^T$ possess the same eigenvalues, but not necessarily the same eigenvectors.
- Symmetric, positive definite matrices always possess real positive eigenvalues.

# General properties 

- Given a matrix $A \in R^{n \times n}$, if we have $n$ distinct eigenvalues, then the $n$ distinct eigenvectors are linearly independent. A matrix is called *defective* if it has less than $n$ linearly independent eigenvectors. A non defective matrix actually requires $n$ linearly independent eigenvectors, although it is not required to have $n$ distinct eigenvalues.
- The matrix determinant $\det(A)$ is the product of its eigenvalues, hence $\det(A) = \prod_{i = 1}^{n}\lambda_i$, where the eigenvalues can be possibly repeated.
- The matrix trace $tr(A)$ is the sum of its eigenvalues, hence $tr(A) = \sum_{i = 1}^{n}\lambda_i$, where the eigenvalues can be possibly repeated.

# Spectral theorem and symmetric matrices

There exists an important theorem, which is called *spectral theorem*, for which one can obtain valuable information regarding any random matrix $A \in A^{m \times n}$.

To do so, we start from a first result:

- Given a matrix $A \in R^{m \times n}$, we can always obtain a positive semidefinite and symmetric matrix $S = A^TA \in R^{n \times n}$. 
##### How it can be proven? 

Consider an $A \in R^{n \times m}$ matrix. If we compute $S = A^TA$, each element of $S$ equal to $s_{i,j}$ is computed as the dot product of $i$-th row of $A^T$ and the $j$-th column of A. 

1) The $i$-th row of $A^{T}$ is equal to the $i$-th column of $A$. This means that $s_{i,i} = \sum_{k = 1}^n a_{ki}^2 = \|a_i\|^2 \geq 0$, hence each element of the diagonal of the matrix is non negative. 
2) The $S$ matrix is symmetric because $(A^TA)^T = (A)^T(A^T)^T = A^TA$. 
3) The $S$ matrix is positive semidefinite, because $x^T(A^TA)x = (Ax)^TAx = \|Ax\|^{2}\geq 0$.

--- 

This result is very important because of two reasons:

1) $\|Ax\|^2 = x^T A^T Ax = x^TSx$ 
2) $(Ax)\cdot(Ay) =x^T(A^TA)x$ 

Hence, we can define the **spectral theorem**, for which, if a square matrix $A \in R^{n \times n}$ is symmetric, there exists an orthonormal basis of the corresponding vector space $V$ consisting of eigenvectors of $A$, and each eigenvalue is real.

Related topics:

- [Determinant and trace](Determinant%20and%20trace.md)
- [Image and kernel of matrices](../Vector%20spaces%20and%20matrices/Image%20and%20kernel%20of%20matrices.md)
- [Orthonormal basis](../Analytic%20geometry/Orthonormal%20basis.md)
- [Eigendecomposition and diagonalization](Eigendecomposition%20and%20diagonalization.md)
