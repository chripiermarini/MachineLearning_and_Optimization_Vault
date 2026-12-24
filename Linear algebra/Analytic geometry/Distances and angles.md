Tags:
- #linear-algebra 
- #analytic-geometry 

After defining the concepts of [Inner product](Inner%20product.md) and [Norms](Norms.md), we can now apply it to define formal methods to compute vector distances and orientation one with respect of the other. 

For all the following example, we will consider an inner product space $(V, \langle \cdot,\cdot \rangle)$. We will also consider always two vectors $x,y \in V$ .
# Distance between vectors

The *distance* between the two vectors is computed either using an induced norm or directly an inner product:

$$
d(x,y) = \Vert x - y\Vert = \sqrt{\langle x-y,x-y \rangle}.
$$

If we used the *dot product* as inner product, then the above metric is called *Euclidean distance*.

Following the properties of inner products, we know that the distance mapping benefits from the following properties:

1) It is *positive definite*.
2) It is *symmetric*.
3) The following inequality holds: $d(x,z) \leq d(x,y) + d(y,z)$.

# Angles and orthogonality

We can also define angles $\omega$ between vectors. To do that, we exploit the Cauchy-Scwharz inequality, in the following way:

$$
-1 \leq \frac{\langle x,y \rangle}{\Vert x\Vert \cdot \Vert y\Vert} \leq 1.
$$

Assuming that x and y are not 0, the above ratio is equal to $\cos \omega$, where $\omega$ is the angle between the two vectors.

Knowing this, we have now a method to also define if two vectors are *orthogonal* with each other. Specifically, two vectors are orthogonal if their inner product is 0. Results come from the fact that, if two vectors are orthogonal, then

$$
\cos \omega = \frac{\langle x,y \rangle}{\Vert x\Vert \cdot \Vert y\Vert} = 0.
$$

Furthermore, if the two vectors are *unit vectors* (i.e. norm equal to 1), then the vectors are called *orthonormal*.
##### Attention!

It is important to state that orthogonality depends on the type of inner product of the inner product space. The product between two vectors can also be not 0, if another type of inner product is employed. 

# Orthogonal matrices

Related to [Matrices](../Vector%20spaces%20and%20matrices/Matrices.md), we a matrix to be *orthogonal* if and only if the columns of the matrix are orthonormal, which basically entails that

$$
AA^T = I = A^TA \longrightarrow A^T = A^{-1}
$$

Orthogonal matrices benefit from two very nice featurs:

1) Transformations by orthogonal matrices do not change the norm of the original vector:

$$
\Vert Ax\Vert^2 = (Ax)^T(Ax) = x^TA^TAx = x^Tx = \Vert x\Vert^2.
$$

2) Transformation by orthogonal matrices do not change the orientation of the original vectors as well:

$$
\cos \omega = \frac{\langle Ax, Ay \rangle}{\Vert Ax\Vert\cdot\Vert Ay\Vert} = \frac{x^TA^TAy}{\Vert x\Vert \cdot \Vert y\Vert} = \frac{x^Ty}{\Vert x\Vert\cdot \Vert y\Vert}.
$$

This actually means that *any transformation using orthogonal matrices preserves distances and angles*.

Related topics:

- [Inner product](Inner%20product.md)
- [Norms](Norms.md)
- [Matrices](../Vector%20spaces%20and%20matrices/Matrices.md)
- [Orthonormal basis](Orthonormal%20basis.md)
- [Projections](Projections.md)
- [Rotations](Rotations.md)
