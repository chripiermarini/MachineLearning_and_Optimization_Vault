Almost sure convergence is especially important for the **Strong Law of Large Numbers**. By definition, $X_n \to X$ almost surely if

$$
\mathbb{P}\left(\lim_{n \to \infty} X_n = X\right) = 1
$$

Hence, with probability one, a trajectory $X_n(\omega)$ converges to $X(\omega)$: for every $\varepsilon \gt 0$ there exists an index $N(\omega,\varepsilon)$ such that

$$
|X_n(\omega) - X(\omega)| \le \varepsilon \quad \text{for all } n \ge N(\omega,\varepsilon)
$$

That is, after a certain point the trajectory never leaves the $\varepsilon$-neighbourhood of the limit again.

Example:

Let $X_n \in \lbrace0,1\rbrace$ with $\mathbb{P}(X_n = 1) = 1/n^2$. Then

$$
\sum_{n=1}^{\infty} \mathbb{P}(X_n = 1) = \sum_{n=1}^{\infty} \frac{1}{n^2} = \frac{\pi^2}{6} \lt \infty
$$

By the first Borel–Cantelli lemma, with probability one only finitely many of the events $\lbrace X_n = 1\rbrace$ occur. Therefore, for almost every $\omega$ there exists $N(\omega)$ such that $X_n(\omega) = 0$ for all $n \ge N(\omega)$, and consequently $X_n \to 0$ almost surely.

