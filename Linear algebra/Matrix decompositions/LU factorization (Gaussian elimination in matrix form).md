Tags:
- #matrix-decomposition 

Consider a matrix $A \in R^{n \times n}$. In this first case, we will consider only squared matrices, but in general this factorization can be done also for rectangular matrices.

The Gaussian elimination procedure involves the transformation of a matrix $A$ into the row-echelon form. To do that, we perform multiple *elimination steps*, for which we take either a row or column of the matrix and we either sum or subtract another row or column, possibly pre-multiplied by a scalar coefficient. The idea is to **create progressively an upper triangular matrix**.

This procedure can be formalised through elimination matrices $E_{ij}$, which are identity matrices with one additional non-zero entry, $-\ell_{ij}$, in position $(i,j)$. Pre-multiplying by $E_{ij}$ subtracts $\ell_{ij}$ times the $j$-th row from the $i$-th row.

When multiple elimination steps must be performed, it is represented by pre multiplying progressively the corresponding elimination matrices. Given $U$ the upper triangular matrix resulting from the Gaussian elimination, we can then say

$$
U = (E_{ij} \dots E_{zl})A
$$
where each pair ${ij}, \dots, {zl}$ represent the row elimination step. 

The **result of the multiplication of the $E_{ij}$ matrices** is the inverse of the lower triangular matrix $L$ we need to pre-multiply the $U$ matrix by, in order to have A:

$$
L = (E_{ij} \dots E_{zl})^{-1} = (E_{zl}^{-1} \dots E_{ij}^{-1}).
$$
This way, we can basically have $A = LU$, which is the **factorization of the $A$ matrix by a lower triangular matrix $L$ and an upper triangular matrix $U$**.

# A worked example

$$A=\begin{bmatrix}2&1&1\\4&5&4\\-2&5&6\end{bmatrix}$$

**Step 1 (first column).** The pivot is $2$, so $\ell_{21}=4/2=2$ and $\ell_{31}=-2/2=-1$. We compute $r_2 \leftarrow r_2-2r_1$ and $r_3 \leftarrow r_3+r_1$:

$$\begin{bmatrix}2&1&1\\0&3&2\\0&6&7\end{bmatrix}$$

**Step 2 (second column).** The pivot is $3$, so $\ell_{32}=6/3=2$. We compute $r_3 \leftarrow r_3-2r_2$:

$$U=\begin{bmatrix}2&1&1\\0&3&2\\0&0&3\end{bmatrix}$$

In matrix form, $E_{32}E_{31}E_{21}A=U$, hence

$$L=E_{21}^{-1}E_{31}^{-1}E_{32}^{-1}=\begin{bmatrix}1&0&0\\2&1&0\\-1&2&1\end{bmatrix}$$

The multipliers go directly into $L$, and $A=LU$.

#### A small trick

Row $i$ of $L$ tells how to rebuild row $i$ of $A$ from the rows $u_j$ of $U$. For the third row, $(-1,2,1)$ gives

$$-u_1+2u_2+u_3=-(2,1,1)+2(0,3,2)+(0,0,3)=(-2,5,6)$$

which is the third row of $A$. With a wrong sign, $\ell_{31}=+1$, we would get $(2,7,8)$, revealing the mistake.