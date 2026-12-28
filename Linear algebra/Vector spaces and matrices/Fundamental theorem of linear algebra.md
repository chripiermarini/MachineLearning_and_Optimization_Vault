Tags: 
- #vector-spaces 

Consider a matrix $A \in \mathbb{R}^{m \times n}$, $r = \mathrm{rk}(A)$. We are now going to define here the **Fundamental Theorem of Linear Algebra**, where important relationships regarding Images and Kernels of the linear mapping defined by $A: V \rightarrow W$ are defined.

![Screenshot 2026-12-26 alle 18.49.25](../../Pictures/Screenshot%202026-12-26%20alle%2018.49.25.png)

# Dimensions

Quick rule: if $A \in R^{m \times n}$, then the input dimension is $n$ and the output dimension is $m$.  Formally speaking, the first part of the theorem states that $dim(V) = dim(Im(A)) + dim(Ker(A))$. From this part, we already know that $dim(Im(A)) = rk(A)$, then $dim(Ker(A)) = n - rk(A)$.

Second, the relationship between the kernel $\ker(A)$ and the row space $\mathrm{Im}(A^T)$.

Let $a_i \in \mathbb{R}^n$ be the $i$-th row of $A$, written as a column (that is, the $i$-th column of $A^T$). If $x \in \ker(A)$, then $Ax = 0$, so
$$a_i^T x = 0 \quad \forall i = 1, \dots, m$$

Every $v \in \mathrm{Im}(A^T)$ is a linear combination $v = \sum_{i=1}^m y_i a_i = A^Ty$, hence
$$v^T x = \sum_{i=1}^m y_i \, a_i^T x = 0$$

Therefore $\ker(A) \perp \mathrm{Im}(A^T)$. Moreover, $\dim \ker(A) + \dim \mathrm{Im}(A^T) = (n - r) + r = n$, so they are **orthogonal complements** in $\mathbb{R}^n$.

Applying the same argument to $A^T$ gives $\ker(A^T) \perp \mathrm{Im}(A)$ in $\mathbb{R}^m$.

| Subspace           | Lives in       | Dimension |
| ------------------ | -------------- | --------- |
| $\mathrm{Im}(A)$   | $\mathbb{R}^m$ | $r$       |
| $\ker(A^T)$        | $\mathbb{R}^m$ | $m-r$     |
| $\mathrm{Im}(A^T)$ | $\mathbb{R}^n$ | $r$       |
| $\ker(A)$          | $\mathbb{R}^n$ | $n-r$     |
# Ortogonality

$$\ker(A) = \mathrm{Im}(A^T)^{\perp}, \qquad \ker(A^T) = \mathrm{Im}(A)^{\perp}$$
And in general:
$$
\mathbb{R}^n = \mathrm{Im}(A^T) \oplus \ker(A), \qquad \mathbb{R}^m = \mathrm{Im}(A) \oplus \ker(A^T),
$$
with orthogonal summands.

The above important results comes from the fact that the basis of the two groups (Images and Kernels) are orthogonal within their groups and between the groups themselves. Furthermore, given the first part of the Fundamental Theorem of Linear Algebra, the sum of the dimensions is exactly $r + n/m - r$. Hence, the union of the two basis forms a basis for the outer space.

**Proof (first identity).** $Ax = 0$ means that $x$ is orthogonal to every row of $A$, hence to all their linear combinations, that is, to $\mathrm{Im}(A^T)$. Conversely, a vector orthogonal to $\mathrm{Im}(A^T)$ is orthogonal to every row, so $Ax = 0$.
#### Consequences

- $Ax=b$ is solvable iff $b \perp \ker(A^T)$.
- A solution, if it exists, is unique iff $\ker(A)=\{0\}$, i.e. $r=n$.
- Least squares: $b = \text{projection on } \mathrm{Im}(A) + \text{residual in } \ker(A^T)$.
- $\ker(A^TA) = \ker(A)$, so $A^TA$ is invertible iff $r=n$.
