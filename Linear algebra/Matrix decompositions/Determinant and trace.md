Tags:
- #matrix-decomposition 
# Determinant

The *determinant* is an important function for matrix analyses and matrix decomposition. The determinant is an object that directly maps for any squared matrix $A \in R^{n \times n}$ a real number $\det(A)$. To compute the determinant of a matrix, one can use the *Laplace Expansion*, for which 

$$
\det(A) = \sum_{k=1}^{n}(-1)^{k + j}a_{kj}\det(A_{k,j})
$$
The relevancy of the determinant stems, at first, from the fact that a matrix is *invertible* if and only if $\det(A)\neq 0$. Furthermore, it can be proven that in general a matrix is *invertible* if and only if $rk(A) = n$, hence when the matrix is full rank.

Other properties of the determinant are the following:

- The determinant of an **upper (or lower) triangular matrix** is the product of the numbers on the diagonal. 
- $\det(A) = \det(A^{T})$.
- $\det(AB) = \det(A)\det(B)$.
- $\det(\lambda A) = \lambda^{n}\det(A)$
- If $A$ is regular/invertible, then $\det(A) = \frac{1}{\det(A)}$
- *The determinant is invariant of the choice of basis of a linear mapping*. 
- *Swapping two rows or two columns of the matrix A changes the sign of $\det(A)$*.
# Traces

Another important function that characterises a matrix is the *trace* function. The trace itself is the sum of all the values which are on the diagonal of a matrix, hence
$$
tr(A) = \sum_{i=1}^{n}a_{ii}.
$$
The properties of the trace are the following:

- $tr(A +B) = tr(A) + tr(B)$.
- $tr(\lambda A)= \lambda tr(A)$.
- $tr(AB) = tr(A) tr(B)$.
- The trace is completely independent from the basis chosen. 
# Characteristic polynomial

After defining the concepts of determinant and trace, we can now introduce the *characteristic polynomial*. This polynomial, computed for a given square matrix $A \in R^{n \times n}$ and scalar $\lambda \in R$, is essential to compute the eigenvalues and eigenvectors of a matrix $A$. 

Specifically for a scalare value $\lambda \in R$ and matrix $A$, the characteristic polynomial of $A is the following:

$$
p_A(\lambda) = c_0 + c_1 \lambda + \dots + c_{n-1} \lambda^{n-1} + (-1)^n \lambda^n,
$$

with $c_0, \dots c_{n-1} \in R$. Furthermore, $c_0 = \det(A)$ and $c_{n-1} = (-1)^{n-1}tr(A)$.

Related topics:

- [Matrices](../Vector%20spaces%20and%20matrices/Matrices.md)
- [Rank (Matrices)](../Vector%20spaces%20and%20matrices/Rank%20%28Matrices%29.md)
- [Eigenvalues and eigenvectors](Eigenvalues%20and%20eigenvectors.md)
