Tags:
- #linear-algebra
- #matrix-analisys

Matrices play a vital role in linear algebra. They are widely used to represent systems of linear equations compactly, but they also represent linear functions. 

As a **general definition**, we define matrices in the following way: given $m,n \in \mathbb{N}$, a real-value $(m,n)$ matrix A is an $m \cdot n$ tuple of elements $a_{ij}, i = 1, \dots, n, j = 1, \dots m$ which is ordered according to the following scheme:

$$

\boldsymbol{A} =
\begin{bmatrix}
a_{11} & a_{12} & \cdots & a_{1n} \\
a_{21} & a_{22} & \cdots & a_{2n} \\
\vdots & \vdots &        & \vdots \\
a_{m1} & a_{m2} & \cdots & a_{mn}
\end{bmatrix},
\quad a_{ij} \in \mathbb{R}\,.

$$
# Matrix operations

Matrix addition of $A,B \in R^{n \times m}$  entails that $C = A + B$ is a matrix $\in R^{n \times m}$ where the two matrices are summed up *element-wise*, hence $c_{ij} = a_{ij} + b_{ij}, \forall i \in n, j \in m$.

Matrix multiplication is different. *Element-wise* matrix multiplication exists (it is called *Hadamard product*), yet vectors and matrices are usually multiplied using the *dot product* technique. 

First, it is mandatory to check that, given two matrices $A \in R^{n \times m}$ and $B \in R^{m \times p}$, the second dimension of the first is equal to the first dimension of the second matrix. Then, the multiplication is done as follows:

$$
\sum{}
$$

# Matrix properties

1) Associativity:

$$

\forall A \in R^{m \times n}, B^{n \times p}, C ^{p \times q} : (AB)C = A(BC)

$$
2) Distributivity:

$$

\forall A,B \in R^{m \times n}, C,D \in R^{m \times p} : \\
(A + B)C = AC + BC \\
A(C+D) = AC + AD

$$
3) Multiplication with Identity matrix $I$:

$$ 

\forall A \in R^{m\times n}:
AI_n = I_mA

$$
# Inverse and Transpose

Given a matrix $A$, we define $B = A^{-1}$ the *inverse matrix* of $A if and only if $AB = I = BA$. 