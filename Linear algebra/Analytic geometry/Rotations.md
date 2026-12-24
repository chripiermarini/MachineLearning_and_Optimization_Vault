Tags:
- #analytic-geometry 

By definition, a *rotation* is a linear mapping (an automorphism, hence a bijective mapping from V to V) that rotates a plane by an angle $\theta$.

Rotations are linear mapping so that we can express them by a *rotation matrix* $R(\theta)$. Rotation preserves both the distances of the vectors $\Vert x-y \Vert =\Vert R(x) -R(y)\Vert$ and the relative angle between vectors. Finally, rotations around in 3D are generally non commutative.

# Rotations in 2D

Consider the standard basis for $R^2$, being $e_1, e_2 = [1,0], [0,1]$. We want to compute $R(\theta)$.In order to do that, we use trigonometry:

![Screenshot 2026-12-22 alle 15.32.55](../../Pictures/Screenshot%202026-12-22%20alle%2015.32.55.png)

For the above figure, we are able to state that

$$
\begin{gathered}
\Phi(e_1) = [ \cos\theta, \sin\theta] \cr
\Phi(e_2) = [ - \sin\theta, \cos\theta] \cr
\end{gathered}
$$

And hence

$$
\boldsymbol{R}(\theta)
= \begin{bmatrix} \Phi(\boldsymbol{e}_1) & \Phi(\boldsymbol{e}_2) \end{bmatrix}
= \begin{bmatrix}
\cos\theta & -\sin\theta \cr
\sin\theta & \phantom{-}\cos\theta
\end{bmatrix} .
$$

# Rotations in 3D

In three dimensions the complexity is higher, as we may want to rotate around the x, y and z axis. Consider then the usual standard basis $e_1, e_2, e_3$. A *rotation mapping* $R(\theta)$ can be computed as follows:

- **Rotation about the $\boldsymbol{e}_1$-axis**

$$
\boldsymbol{R}_1(\theta)
= \begin{bmatrix} \Phi(\boldsymbol{e}_1) & \Phi(\boldsymbol{e}_2) & \Phi(\boldsymbol{e}_3) \end{bmatrix}
= \begin{bmatrix}
1 & 0 & 0 \cr
0 & \cos\theta & -\sin\theta \cr
0 & \sin\theta & \cos\theta
\end{bmatrix} .
$$

Here, the $\boldsymbol{e}_1$ coordinate is fixed, and the counterclockwise rotation is performed in the $\boldsymbol{e}_2 \boldsymbol{e}_3$ plane.

- **Rotation about the $\boldsymbol{e}_2$-axis**

$$
\boldsymbol{R}_2(\theta)
= \begin{bmatrix}
\cos\theta & 0 & \sin\theta \cr
0 & 1 & 0 \cr
-\sin\theta & 0 & \cos\theta
\end{bmatrix} .
$$

If we rotate the $\boldsymbol{e}_1 \boldsymbol{e}_3$ plane about the $\boldsymbol{e}_2$ axis, we need to look at the $\boldsymbol{e}_2$ axis from its “tip” toward the origin.

- **Rotation about the $\boldsymbol{e}_3$-axis**

$$
\boldsymbol{R}_3(\theta)
= \begin{bmatrix}
\cos\theta & -\sin\theta & 0 \cr
\sin\theta & \cos\theta & 0 \cr
0 & 0 & 1
\end{bmatrix} .
$$

Related topics:

- [Distances and angles](Distances%20and%20angles.md)
- [Matrices](../Vector%20spaces%20and%20matrices/Matrices.md)
- [Projections](Projections.md)
