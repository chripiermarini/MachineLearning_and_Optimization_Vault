The central topic of the entire folder is about giving information and basic definition regarding *functions*, which are mappings between points in a subspace $V$ (called *domain*) to another subspace $W$ (which will be called *codomain/image*).

As an example, recall the concept of dot product (from [[Inner product]]). The inner product, as a function, can be defined as 

$$
\begin{aligned}
&f: &\mathbb{R}^2 \rightarrow \mathbb{R} \\
& &\textbf{x} \rightarrow x_1^2 + x_2^2.
\end{aligned}
$$
We will focus on the concepts of differentiation, as a way to calculate the function variations in its domain. 

# Differentiation of univariate function

To formally define the concept of differentiation, we recall first the concept of *difference quotient*. A difference quotient

$$
\frac{\delta f}{\delta x} := \frac{f(x+\delta x) - f(x)}{\delta x}
$$
is, by definition, the slope of the secant line through two points on the graph $f$. From the above definition, we can define formally the concept of *derivative*:

$$
\frac{d f}{d x} = \lim_{h \rightarrow0} \frac{f(x+ h) - f(x)}{h}.
$$
The derivative of a function define the direction of steepest ascent. 