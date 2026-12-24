Tags: 
- #analytic-geometry 
Projections are ones of the most important linear transformations in analytical geometry. Among all, its value lies in the fact that, in machine learning, many applications require to reduce the high dimensionality of the data into a smaller subspace, where the information value is highest. The projection operator can help in this scenario.

Formally speaking, let's consider a vector space $V$ and a subspace $U \subseteq V$. A *projection function* $\pi: V \rightarrow U$ is a linear mapping such that $\pi^2 = \pi  \circ \pi = \pi$.  

In matrix form, a projection matrix $P$ satisfies $P^2 = P$, and it is orthogonal if and only if $P = P^\top$.
##### What $\pi^2 = \pi$ really says

Assume $U = \operatorname{Im}\pi$. Idempotency implies two facts.

1. **$\pi$ is the identity on $U$.** If $u \in U$, then $u = \pi(x)$ for some $x$, and $\pi(u) = \pi(\pi(x)) = \pi(x) = u$. Projecting a point already in $U$ does not move it, and projecting twice is the same as projecting once.
2. **The space splits into two parts**, $V = U \oplus \ker\pi$.
   * *Existence:* every $x \in V$ can be written as
   $$x = \underbrace{\pi(x)} _{\in\  U} + \underbrace{(x - \pi(x))} _{\in\  \ker\pi},$$
   since $\pi(x - \pi(x)) = \pi(x) - \pi^2(x) = 0$.
   * *Uniqueness:* if $v \in U \cap \ker\pi$, then $v = \pi(v) = 0$ (by fact 1 and $v \in \ker\pi$), so $U \cap \ker\pi = \lbrace0\rbrace$ and the decomposition is unique.
# Orthogonal projections

From now on we focus on **orthogonal projections**, defined with respect to an inner product $\langle\cdot,\cdot\rangle$ on $V$ with induced norm $\Vert\cdot\Vert$. The orthogonal projection $\pi_U(x)$ of $x \in V$ onto $U$ is the point of $U$ satisfying (equivalently):

1. **Minimum distance:** $\pi_U(x) = \arg\min_{y \in U} \Vert x - y\Vert$;
2. **Orthogonality:** $x - \pi_U(x) \perp U$, i.e. $\ker\pi_U = U^\perp$.

### Projection onto one-dimensional space

To understand how projection works, let's assume that $U$ is a 1-dimensional space, and we have $x \in V$. We want to compute $\pi_{U}(x)$, hence the projection of x onto U. 

We define the following lines:

- The basis of $U$ is a simple vector $b$, such that we can compute any vector along the 1-dimensional space (a line) as $\lambda b$;
- The projection of a point x in V onto U provides the point $\pi_{U}(x) \in U$ at minimum distance from x, hence, formally speaking:

$$
\pi_U(x) = \arg \min_{y \in U} \Vert y - x\Vert.
$$

- Furthermore, the segment $x - \pi_U(x)$, being $\pi$ an orthogonal projection, is orthogonal to all the vectors $x \in U$. Hence, we have that $\langle \pi_U(x) - x, \lambda b \rangle = \langle \lambda b - x, b \rangle = 0$.  

Given this premises, we can compute the transformation matrix $P_{\pi}$ as follows:

1) We compute the $\lambda$: 
   $$\langle x,b \rangle - \lambda \langle b, b \rangle = 0 \quad \Rightarrow \quad \lambda = \frac{\langle x,b \rangle}{\Vert b\Vert^2}$$
2) Assuming inner product is dot product, we compute 

$$
\pi_{U}(x) = \lambda b = \frac{b^Tx}{\Vert b\Vert^2}b
$$

3) We compute the transformation matrix $P_{\pi}$:

$$
b\lambda = b\frac{b^Tx}{\Vert b\Vert^2} \rightarrow P_{\pi} = \frac{bb^T}{\Vert b\Vert^2}.
$$

### Projection onto m-dimensional spaces

Now we are going to expand this method to project any point in V onto $U$, assuming that the dimension of $U$ is $m \gt 1$.

The procedure is identical as before, just expanding the basis of the function to an ordered set of linearly independent vectors $B = \langle b_1, \dots, b_m \rangle$.

1) $\pi_U(x)$ is the orthogonal projection of x onto b, hence it has to be orthogonal w.r.t. all the vectors of the basis $B$:

$$
b_i^T(x - B\lambda) = 0 \text{ }\forall i = 1,\dots m
$$

2) The linear system of equation then becomes the following:

$$
\begin{gathered}
B^T(x - B \lambda) = 0 \cr
B^Tx - B^TB \lambda = 0 \cr
\lambda = (B^TB)^{-1}B^Tx
\end{gathered}
$$

3) The closed form of the projection is then $\pi_{U}(x) = B\lambda = B(B^TB)^{-1}B^Tx$.
4) The projection matrix is then $P_{\pi} = B(B^TB)^{-1}B^T$ 

Recognise that we have used the *pseudo-inverse* $(B^TB)^{-1}B^T$ of the rectangular matrix $B$. The inner part of the pseudo-inverse can be computed as the B matrix (being a basis) is invertible.

##### Attention

If you are given a generating set B of V, always make sure beforehand that this generating set is actually a *basis*. Such basis, by definition, must be composed by linearly independent columns.

# Projection onto Affine subspaces

Finally, after defining how projections work in $m$-dimensional subspaces, we can define formally projections onto [Affine subspace](../Vector%20spaces%20and%20matrices/Affine%20subspace.md)s.

![Screenshot 2026-12-22 alle 15.10.51](../../Pictures/Screenshot%202026-12-22%20alle%2015.10.51.png)

Consider the affine subspace $L = x_0 + U$, where $x_0$ support point and U is the direction space. Consider $b_1$ the basis vectors of U. 

The point $y \in L$ which is the projection of x onto U is $\arg \min_{y \in L} \Vert x - y\Vert$. Since y is in L, then we can define it $y = x_0 + u$, and the above minimum is then $\arg \min_{y \in L} \Vert(x - x_0) - u\Vert$, which is ultimately $\pi_U(x - x_0)$.

This point belongs to U though. In order to compute the related point in L, we need to add $x_0$, and hence 

$$
\pi_L(x) = x_0 + \pi_U(x - x_0).
$$

Furthermore, the distance between x and L is also the distance between U and $x -x_0$.

Related topics:

- [Inner product](Inner%20product.md)
- [Orthogonal complement](Orthogonal%20complement.md)
- [Orthonormal basis](Orthonormal%20basis.md)
- [Affine subspace](../Vector%20spaces%20and%20matrices/Affine%20subspace.md)
- [Image and kernel of matrices](../Vector%20spaces%20and%20matrices/Image%20and%20kernel%20of%20matrices.md)
