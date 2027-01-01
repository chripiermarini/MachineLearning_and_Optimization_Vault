Tags:
- #vector-calculus 

Consider a function $f(x)$ where $x = (x_1, \dots, x_n)^T$. The function $f$ is then a *multivariable function*, as it depends on more than one variable. For this case, we can consider the differentiation of such function with respect to a single variable (or a subset of variables).

# The gradient

The generalization of the concept of derivative in the multivariable case is the *gradient* of the function $f$. The gradient of a scalar function (that is, the gradient of a function $f: \mathbb{R}^n \rightarrow \mathbb{R}$) is the collection of the *partial derivatives* of the function $f$. Hence, the gradient of a scalar function is the following vector

$$
\nabla f = \frac{df}{dx} = \left[ \frac{df}{dx_1}, \frac{df}{dx_2}, \cdots, \frac{df}{dx_n}\right]^T \in R^{n}.
$$

The elements of the gradients are the partial derivatives of the function $f$.  This function allows to compute geometrically the slope of a function in a specific point.

# The Jacobian

We now consider the case in which we have a multivariable function which is *vectorial*, meaning that it does not map to a scalar but rather to a higher space $f: R^n \rightarrow R^m$. Hence, for this case we now consider the function 

$$
f(x) = (f_1(x), f_2(x), \dots f_m(x))^T
$$
The Jacobian is an $R^{m \times n}$ matrix which contains, in each row, the gradient of each inner function in the $i$-th row:

$$
\mathbf{J}_{\mathbf{f}} = \nabla f^T = \frac{\mathrm{d}\mathbf{f}}{\mathrm{d}\mathbf{x}} = 
\begin{bmatrix}
  \dfrac{\partial f_1}{\partial x_1} & \dfrac{\partial f_1}{\partial x_2} & \cdots & \dfrac{\partial f_1}{\partial x_n} \\[10pt]
  \dfrac{\partial f_2}{\partial x_1} & \dfrac{\partial f_2}{\partial x_2} & \cdots & \dfrac{\partial f_2}{\partial x_n} \\[10pt]
  \vdots & \vdots & \ddots & \vdots \\[6pt]
  \dfrac{\partial f_m}{\partial x_1} & \dfrac{\partial f_m}{\partial x_2} & \cdots & \dfrac{\partial f_m}{\partial x_n}
\end{bmatrix} \in \mathbb{R}^{m \times n}

$$
# The Hessian

Finally, in order to compute the second order derivative of the multivariable function $f$, one can compute the so-called *Hessian matrix*, which is the collection of the second order derivatives in matrix form. In essence, the hessian matrix is computed as the gradient of the $i$-th component of the gradient. Basically, the *Hessian is the Jacobian of the gradient*. Hence, we can obtain the matrix:

$$
\mathbf{H}_f = \nabla^2 f = 
\begin{bmatrix}
  \dfrac{\partial^2 f}{\partial x_1^2} & \dfrac{\partial^2 f}{\partial x_1 \partial x_2} & \cdots & \dfrac{\partial^2 f}{\partial x_1 \partial x_n} \\[10pt]
  \dfrac{\partial^2 f}{\partial x_2 \partial x_1} & \dfrac{\partial^2 f}{\partial x_2^2} & \cdots & \dfrac{\partial^2 f}{\partial x_2 \partial x_n} \\[10pt]
  \vdots & \vdots & \ddots & \vdots \\[6pt]
  \dfrac{\partial^2 f}{\partial x_n \partial x_1} & \dfrac{\partial^2 f}{\partial x_n \partial x_2} & \cdots & \dfrac{\partial^2 f}{\partial x_n^2}
\end{bmatrix}

$$

Each $i$-th row represents the gradient of the $i$-th partial derivative of the original gradient. The matrix allows to compute the curvature of a function f in a specific point. The Hessian matrix, for functions $f \in C^2$, is **symmetric**.
