Tags:
- #linear-algebra 
- #vector-spaces

I will present here a sequence of concepts which will lead to define a basis of vector space.

Let's consider $V = (\mathbb{V}, +, \cdot)$ a vector space, and $B = (x_1, \dots, x_n)$. a set of linearly independent vectors of V.

1) We define B a *generating set* of V if all the vectors of V can be computed as a linear combination of the vectors in B. We say that the set of all the vectors which can be computed as linear combination of of the vectors in B is the *span* of B. If B is a generating set of V, then we say that V is *spanned* by B, i .e. $V = \text{span}[B]$. 
2) The minimal set of linearly independent vectors which spans V (i.e. the minimum generating set of V) is called *basis* of V. Formally, we say that if $B = basis[V]$ then $V = span[B]$ and $\nexists \bar{B} \subset B \text{ s.t. } V = span[\bar{B}]$. 
3) B also represents the maximal set of linearly independent vectors of V, meaning that adding any other vector of V into B will create a linearly dependant set. Finally, all the vectors of $V$ are computed by a *unique* linear combination of the vectors in B.
4) The number of vectors in a basis B of the set V represent the *dimension* of V.

Related topics:

- [Vectors and vectorial space](Vectors%20and%20vectorial%20space.md)
- [Rank (Matrices)](Rank%20%28Matrices%29.md)
- [Orthonormal basis](../Analytic%20geometry/Orthonormal%20basis.md)
