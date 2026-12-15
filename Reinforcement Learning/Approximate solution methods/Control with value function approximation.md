We then can modify the policy iteration (divided in policy evaluation and policy improvement), and employ the *approximate* policy evaluation $\hat{q}( \cdot, \cdot, \textbf{w}) \approx q_{\pi}$.   

So the main step is to move from the single value function $v(s,\pi)$ to the action-value function approximation $\hat{q}$. 

The update of the parameter $\textbf{w}$ is similar to the one with the simple state-value function, substituting what we did with the action-value function.

$$
\Delta w = \alpha(q_\pi(S, A) - \hat{q}(S,A,  \textbf{w})) \nabla_w \hat{q}(S, A, \textbf{w})
$$
Like prediction, we must substitute a *target* for $q_\pi(S,A)$, and we can apply the same function as above for MC, TD and TD($\lambda$).

On a practical note: **bootstrapping** generally works for this kind of problem. Usually, Monte Carlo suffers from the fact that the variance of the rewards usually kills the estimation. TD works fine, but in general TD(0) might be too biased. Usually, TD($\lambda$) works better, but the lambda parameter must be selected optimally.

![Screenshot 2026-12-12 alle 09.51.08](Screenshot%202026-12-12%20alle%2009.51.08.png)


Really useful is **Gradient Q-learning**.