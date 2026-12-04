Tags:
- #probability-and-statistics 
- #probability-distribution 

The Empirical Cumulative Distribution Function is the *distribution function associated with the empirical measure of the sample*. In simple words, given a certain sample population, it is the step function that defines the percentage of the sample which value is below a certain input (the cumulative probability function). Given $n$ points, it is the function that jumps by $\frac{1}{n}$ every step.  

In formal terms, assumed *i.i.d* $X_i$, it can be written as 

$$
F_n(t) = \frac{1}{n}\sum_{i = 1} ^{n} \mathbb{1}_{x_i \leq t}
$$
Of course, this CDF depends heavily on the sample we extracted of the population, but still it can be exploited and used to estimate the true CDF of the population.  In fact, the *Glivenko-Cantelli theorem* actually proves that by the strong law of the large numbers, $F_n(t)$ converges to $F(t)$ almost surely. Hence,

$$
\sup_{t \in \mathbb{R}} | F_n(t) - F(t) | \rightarrow 0  
$$
as $n \rightarrow \infty$ 