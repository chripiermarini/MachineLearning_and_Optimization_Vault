Projections are ones of the most important linear transformations in analytical geometry. Among all, its value lies in the fact that, in machine learning, many applications require to reduce the high dimensionality of the data into a smaller subspace, where the information value is highest. The projection operator can help in this scenario.

Formally speaking, let's consider a vector space $V$ and a subspace $U \subseteq V$. A *projection function* $\pi: V \rightarrow U$ is a linear mapping such that $\pi^2 = \pi  \circ \pi = \pi$.  

In matrix form, a projection matrix $P$ satisfies $P^2 = P$, and it is orthogonal if and only if $P = P^\top$.
##### What $\pi^2 = \pi$ really says

Assume $U = \operatorname{Im}\pi$. Idempotency implies two facts.

1. **$\pi$ is the identity on $U$.** If $u \in U$, then $u = \pi(x)$ for some $x$, and $\pi(u) = \pi(\pi(x)) = \pi(x) = u$. Projecting a point already in $U$ does not move it, and projecting twice is the same as projecting once.
2. **The space splits into two parts**, $V = U \oplus \ker\pi$.
   * *Existence:* every $x \in V$ can be written as
   $$x = \underbrace{\pi(x)}_{\in\, U} + \underbrace{(x - \pi(x))}_{\in\, \ker\pi},$$
   since $\pi(x - \pi(x)) = \pi(x) - \pi^2(x) = 0$.
   * *Uniqueness:* if $v \in U \cap \ker\pi$, then $v = \pi(v) = 0$ (by fact 1 and $v \in \ker\pi$), so $U \cap \ker\pi = \{0\}$ and the decomposition is unique.
# Orthogonal projections

From now on we focus on **orthogonal projections**, defined with respect to an inner product $\langle\cdot,\cdot\rangle$ on $V$ with induced norm $\|\cdot\|$. The orthogonal projection $\pi_U(x)$ of $x \in V$ onto $U$ is the point of $U$ satisfying (equivalently):

1. **Minimum distance:** $\pi_U(x) = \arg\min_{y \in U} \|x - y\|$;
2. **Orthogonality:** $x - \pi_U(x) \perp U$, i.e. $\ker\pi_U = U^\perp$.

### Projection onto one-dimensional space

To understand how projection works, let's assume that $U$ is a 1-dimensional space, and we have $x \in V$. We want to compute $\pi_{U}(x)$, hence the projection of x onto U. 

We define the following lines:

- The basis of $U$ is a simple vector $b$, such that we can compute any vector along the 1-dimensional space (a line) as $\lambda b$;
- The projection of a point x in V onto U provides the point $\pi_{U}(x) \in U$ at minimum distance from x, hence, formally speaking:

$$
\pi_U(x) = \arg \min_{y \in U} \| y - x\|.
$$
- Furthermore, the segment $x - \pi_U(x)$, being $\pi$ an orthogonal projection, is orthogonal to all the vectors $x \in U$. Hence, we have that $<\pi_U(x) - x, \lambda b> = <\lambda b - x, b> = 0$.  

Given this premises, we can compute the transformation matrix $P_{\pi}$ as follows:

1) We compute the $\lambda$: 
   $$
	 <x,b> - \lambda <b, b> = 0 \\ \rightarrow \lambda = \frac{<x,b>}{\|b\|^2}
   $$
2) Assuming inner product is dot product, we compute 
$$ 
\pi_{U}(x) = \lambda b = \frac{b^Tx}{\|b\|^2}b
$$
3) We compute the transformation matrix $P_{\pi}$:

$$
b\lambda = b\frac{b^Tx}{\|b\|^2} \rightarrow P_{\pi} = \frac{bb^T}{\|b\|^2}.
$$
