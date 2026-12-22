Tags:
- #vector-spaces 
- #analytic-geometry 

Consider a vector space $V \in R^{m}$. An *orthonormal basis* of $V$ is the maximal set of linearly independent vectors which spans $V$, where all the vectors are orthogonal and their norm is 1. Formally, we have such base is $B = < b_1, \dots, b_n >$ where

$$
\| b_i \| = 0 \text{  } \forall i=1, \dots, n \\
<b_i , b_j> = 0 \text{ } \forall i\neq j.
$$

If we have a basis of a vector space $V$, we can iteratively compute an orthonormal basis of $V$ using the *Gram-Schmidt* process.