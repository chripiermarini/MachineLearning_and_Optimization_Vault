Convergence in probability is especially important for the **Weak Law of Large Numbers**. By definition, $X_n \to X$ in probability if, for every $\varepsilon \gt 0$,

$$
\lim_{n \to \infty} \mathbb{P}\left(|X_n - X| \gt \varepsilon\right) = 0
$$

That is, for large $n$ it is unlikely that $X_n$ lies outside the $\varepsilon$-neighbourhood of $X$ **at that particular step**. This does not prevent a trajectory from leaving the neighbourhood again later, possibly infinitely often.
###### Example

Let $X_n \in \lbrace0,1\rbrace$ be **independent**, with $\mathbb{P}(X_n = 1) = 1/n$. For every $0 \lt \varepsilon \lt 1$,

$$
\mathbb{P}\left(|X_n - 0| \gt \varepsilon\right) = \frac{1}{n} \longrightarrow 0
$$

so $X_n \to 0$ in probability. However,

$$
\sum_{n=1}^{\infty} \mathbb{P}(X_n = 1) = \sum_{n=1}^{\infty} \frac{1}{n} = \infty
$$

Since the events are independent, the second Borel–Cantelli lemma implies that, with probability one, infinitely many of the events $\lbrace X_n = 1\rbrace$ occur. Therefore $X_n$ does **not** converge to $0$ almost surely.

Related:

- [Law of large numbers](Law%20of%20large%20numbers.md)
- [Almost sure convergence](Almost%20sure%20convergence.md)