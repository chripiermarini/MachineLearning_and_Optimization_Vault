Tags:
- #linear-algebra 
- #matrix-analysis 

Consider a matrix $A \in R^{m \times n}$. We define **rank** of the matrix A the maximal number of linearly independent columns of the matrix. 

There are multiple relevant properties referred to the rank of a matrix A:

1) $rk(A) = rk(A^T)$, hence the number of lin. indip. rows of A is equal to the number of lin. indep. columns of A.
2) A matrix is **full rank** if $rk(A) = \min(m,n)$, hence if either all the rows or all the columns of the matrix are linearly independent. If not, the matrix is *rank defincient*. 
3) Consider $M \in R^{n \times n}$ a square matrix. Then, if $rk(A) = n$, the matrix is non-singular/*invertible*.
4) The linearly independent columns of the matrix $A$ span a subspace $U \subseteq R^{m}$ which dimension is $rk(A)$. Such subspace is also called *image* or *range*.
5) Let's consider now the subspace of the solution of the linear system $Ax = 0$. Such subspace is called *kernel* or *null space*. For the **full rank theorem**, we have that

   $$dim(\text{Dominion of x}) = dim(kernel) + dim(image).$$

   Hence, given point 4), we know that $dim(kernel) = n - rk(A)$. (Always recall that the dimension of the dominion is the number of columns of A, as each column has a specific coefficient).

Related topics:

- [Image and kernel of matrices](Image%20and%20kernel%20of%20matrices.md)
- [Matrices](Matrices.md)
- [Basis of a vector space](Basis%20of%20a%20vector%20space.md)
- [Determinant and trace](../Matrix%20decompositions/Determinant%20and%20trace.md)
- [Singular Value Decomposition](../Matrix%20decompositions/Singular%20Value%20Decomposition.md)
