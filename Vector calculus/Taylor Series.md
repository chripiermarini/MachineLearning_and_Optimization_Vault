The Taylor series, by definition, is an approximation of a function in a certain point, given another starting point. The function is represented as an infinite sum of terms, determined of $f$ evaluated at $x_0$.

The **Taylor polynomial** of degree $n$ of $f: \mathbb{R} \rightarrow \mathbb{R}$ at point $x_0$ is defined as 

$$
T_n(x) := \sum_{k=0}^{n} \frac{f^{(k)}(x_0)}{k !} (x - x_0)^{k}
$$
where we have $f^{(k)(x_0)}$ as the $k$-the derivative of the function $f$ (which we assume exists).

The generalization of this concept is the *Taylor series*, for which we are computing the above polynomial with *infinite degree*, meaning:

$$
T_{\infty}(x) = \sum_{n= 0}^{\infty}\frac{f^{(n)}(x_0)}{n!}(x- x_0)^n.
$$
The specific case of the series with $x_0 = 0$ is the *MacLaurin series*.