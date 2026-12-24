Tags:
- #linear-algebra 
- #matrix-analysis 

In mathematics, a **vector** is an element of a vector space. A **vector space** over a field $\mathbb{K}$ is a set $V$ on which the following two operations are defined:

1. **Vector addition**

   $$+ : V \times V \rightarrow V$$

2. **Scalar multiplication**

   $$\cdot : \mathbb{K} \times V \rightarrow V$$

such that, for all $\mathbf{u}, \mathbf{v}, \mathbf{w} \in V$ and all $\alpha, \beta \in \mathbb{K}$, the following axioms hold:

| Axiom                                  | Statement                                                                                    |
| -------------------------------------- | -------------------------------------------------------------------------------------------- |
| Associativity of addition              | $(\mathbf{u} + \mathbf{v}) + \mathbf{w} = \mathbf{u} + (\mathbf{v} + \mathbf{w})$            |
| Commutativity of addition              | $\mathbf{u} + \mathbf{v} = \mathbf{v} + \mathbf{u}$                                          |
| Additive identity                      | $\exists\  \mathbf{0} \in V : \mathbf{v} + \mathbf{0} = \mathbf{v}$                          |
| Additive inverse                       | $\exists\  (-\mathbf{v}) \in V : \mathbf{v} + (-\mathbf{v}) = \mathbf{0}$                    |
| Compatibility of scalar multiplication | $\alpha \cdot (\beta \cdot \mathbf{v}) = (\alpha \beta) \cdot \mathbf{v}$                    |
| Multiplicative identity                | $1 \cdot \mathbf{v} = \mathbf{v}$, where $1$ is the identity of $\mathbb{K}$                 |
| Distributivity over vector addition    | $\alpha \cdot (\mathbf{u} + \mathbf{v}) = \alpha \cdot \mathbf{u} + \alpha \cdot \mathbf{v}$ |
| Distributivity over field addition     | $(\alpha + \beta) \cdot \mathbf{v} = \alpha \cdot \mathbf{v} + \beta \cdot \mathbf{v}$       |
|                                        |                                                                                              |
In practical terms, a vector is a list of numbers, usually written as a *column vector*:

$$
x = \begin{pmatrix}
x_1 \cr
x_2 \cr
x_3
\end{pmatrix}
$$

The *unit vector* $e_i$ is a vector of all 0's except entry $i$, which as value 1. This is also called *one-hot vector*.

# Vector subspace

Given a vector space $V$, we can define $U \subseteq V$ a *vector subspace* if  U is a vector space operations $+$ and $\cdot$ restricted to $U \times U$ and $\mathbb{R} \times U$. 

In general, to recognise if $U$ is a subspace, we need to remember if closure for sum of vectors and scalar multiplication hold, meaning $x + y \in U$ for $x, y \in U$, and $\lambda \dot x \in U$ for $\lambda \in R$ and $u \in U$:

1) Understand if $U \in V$;
2) Understand if $U$ is a subspace: to do that, we need **to check if $0 \in U$, and then $x + y \in U$ and $\lambda * x \in U$, for $x,y \in U, \lambda \in R$.**

Related topics:

- [Groups (Computer Science)](Groups%20%28Computer%20Science%29.md)
- [Basis of a vector space](Basis%20of%20a%20vector%20space.md)
- [Affine subspace](Affine%20subspace.md)
