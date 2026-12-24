Tags:
- #probability-and-statistics 
- #convergence-of-random-variables

The *Law of large numbers* is one of the most fundamentals theorems in probability, and it concerns the asymptotic theory of convergence of random variables. The main idea of the law of large numbers is that the *sample average* of a specific distribution converges in probability to the true mean of the population. 

In other words, we define the *sample average*:

$$
\bar{X} _n = \frac{\sum _{i = 1}^{n} X _i}{n}
$$

and the true mean (*expectation*) of the population:

$$
\mu = \mathbb{E}[X_i]
$$

Hence, we have the convergence in probability

$$
\lim_{n \rightarrow \infty} \mathbb{P}(|\bar{X}_n - \mu(X)| \gt \epsilon) = 0
$$

The above definition concerns the so called *weak law of large numbers*. 

***Proof***:

(easy, but needs Chebyshev's inequality. To-do later.)

# Strong Law of Large Numbers

If $Y_1, Y_2, \dots$ are i.i.d. with $\mathbb{E}|Y_1| \lt \infty$ and $\mu = \mathbb{E}[Y_1]$, then

$$
\frac{1}{n}\sum_{i=1}^{n} Y_i \longrightarrow \mu \quad \text{almost surely}
$$

# Weak Law of Large Numbers

If $Y_1, Y_2, \dots$ are i.i.d. with $\mathbb{E}|Y_1| \lt \infty$ and $\mu = \mathbb{E}[Y_1]$, then, for every $\varepsilon \gt 0$,

$$
\lim_{n \to \infty} \mathbb{P}\left(\left|\frac{1}{n}\sum_{i=1}^{n} Y_i - \mu\right| \gt \varepsilon\right) = 0
$$