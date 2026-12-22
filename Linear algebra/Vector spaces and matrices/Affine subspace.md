Tags:
- #linear-algebra 
- #matrix-analysis 

Consider a subspace $U \subseteq V$ of a vector space $V$, and a point $x_0 \in V$. Then, the subset 

$$
\begin{aligned}
L &= x_0 + U = \{x_0 + u: u \in U\} \\
&= \{v \in V \mid \exists u \in U: v = x_0 + u\} \subseteq V
\end{aligned}
$$

is called *affine subspace* or *linear manifold*. Then, $x_0$ is a *support point* and $U$ is the *direction space*. 

Affine subspaces are also defined using a parametric representation, i.e. we use the ordered basis of the direction space U to generate a linear combination that represents $x \in L$. Hence, we can define $x \in L = x_0 + \lambda_1 \cdot b_1 + \dots + \lambda_n \cdot b_n.$ 

#### Relevant affine subspaces

- 1D affine subspaces are called *lines*: $u = x_0 + a \cdot x_1$.
- 2D affine subspaces are called *plane*: $u = x_0 + a \cdot x_1 + b \cdot x_2$.
- nD affine subspaces are usually called *hyperplanes*.

#### Notes:

1) Affine mappings do not always pass for the origin {0}. For example, any affine space where $U$ is a line and $x_0 = (0,2)$ do not pass for the origin. 
# Affine mappings

Similarly to linear mappings, we can define an affine mapping between two affine spaces. Specifically, consider the spaces $V, W \subseteq R^n$ and a linear mapping $\phi: V \rightarrow W$. Given the point $x_0 \in W$, we define *affine mapping* the function $\Phi: V \rightarrow W$, where $\Phi(x) = x_0 + \phi(x)$. 

Affine mappings benefit from the following properties:

1) Each affine mapping is define as a composition of a linear mapping and a translation. 
2) Composition of affine mapping is also affine. A numerical example below

We work in $\mathbb{R}^2$. Consider two affine mappings:

* $\Phi_1(x) = Ax + a$, with $A = \begin{pmatrix}0&-1\\1&0\end{pmatrix}$ (rotation by 90°) and $a = \begin{pmatrix}1\\0\end{pmatrix}$
* $\Phi_2(y) = By + b$, with $B = \begin{pmatrix}2&0\\0&1\end{pmatrix}$ (scaling by 2 along $x$) and $b = \begin{pmatrix}0\\3\end{pmatrix}$

The composition is:

$$
(\Phi_2\circ\Phi_1)(x) = B(Ax + a) + b = \underbrace{BA}_{\text{linear part}}\,x + \underbrace{Ba + b}_{\text{translation}}
$$

Numerically:

$$
BA = \begin{pmatrix}0&-2\\1&0\end{pmatrix},\qquad Ba+b = \begin{pmatrix}2\\0\end{pmatrix}+\begin{pmatrix}0\\3\end{pmatrix} = \begin{pmatrix}2\\3\end{pmatrix}
$$

Hence $\Phi_2\circ\Phi_1$ is still affine, with linear part $BA$ (the composition of the linear parts) and translation $Ba+b$.

Related topics:

- [[Vectors and vectorial space]]
- [[Image and kernel of matrices]]
