Tags:
- #vector-spaces 
- #analytic-geometry 

Consider a vector space $V \in R^{m}$. An *orthonormal basis* of $V$ is the maximal set of linearly independent vectors which spans $V$, where all the vectors are orthogonal and their norm is 1. Formally, we have such base is $B = \langle b_1, \dots, b_n \rangle$ where

$$
\begin{gathered}
\Vert b_i \Vert = 1 \text{  } \forall i=1, \dots, n \cr
\langle b_i , b_j \rangle = 0 \text{ } \forall i\neq j.
\end{gathered}
$$

If we have a basis of a vector space $V$, we can iteratively compute an orthonormal basis of $V$ using the *Gram-Schmidt* process.