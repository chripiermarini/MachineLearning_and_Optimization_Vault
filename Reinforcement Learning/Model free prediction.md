Tags:
- #reinforcement-learning 

Model-free prediction involves situations in which we cannot model the [[Finite Markov Decision processes]], and still want to solve the problem.

The main two types of algorithms are the *Monte-Carlo learning* and the *Temporal-Difference Learning*.

A good way to differentiate the various models are  the following:

1) With Dynamic programming, we can solve a *known* MDP problem, as we now the underlying model and its dynamics.
2) In Model-free prediction, we want to *estimate* the value function of an *unknown* MDP.
3) In Model-free control, we want to *optimize* the value function of an *unknown* MDP.

# Monte Carlo learning

Very effective and yet not too efficient. It learns from complete episodes, no bootstrapping and model-free. MC methods uses the simplest possible returns and average the returns.

Major caveat: it requires finite processes, all episodes must terminate. 

We use the *empirical mean* return for each possible state. Recall that the return is the proximal reward plus the sum of discounted rewards:

$$
G_t = R_t + \gamma R_{t+1} + \gamma^{2} R_{t+2} + \dots + \gamma^{n} R_{t+n}
$$

##### First-visit Monte-Carlo Policy evaluation

We average the expected return computed the first time we visit each state. By employing the law of large numbers, we expect the sample average to converge to the actual average:

$$
V(s) \rightarrow v_{\pi}(s) \text{ as } N(s)\rightarrow \infty
$$
##### Every-visit Monte-Carlo policy evaluation

We average the expected return computed *every* time we visit each state. By employing the law of large numbers, we expect the sample average to converge to the actual average:

$$
V(s) \rightarrow v_{\pi}(s) \text{ as } N(s)\rightarrow \infty
$$
Very important here is [[Incremental computation of rewards]].

##### Incremental Monte Carlo updates

Apart from the above formula explaining how incremental updates can be computes, for non-stationary problem we can also use a *running mean*, i.e. forget about old episodes:

$$
V(s_t) \leftarrow V(s_t) - \alpha(G_t - V(s_t))
$$
# Temporal Difference (TD) methods

A different class of methods, model-free, *incomplete* episodes by *bootstrapping*. Bootstrapping entails that we update the guess towards another guess. It is the fundamental idea behind TD learning.

On one side, the Monte-Carlo policy evaluation entails the evaluation of the Value function using the expected return $G_t$. In the Temporal Difference, we cannot compute the overall return, but we can compute is the immediate estimate of the future state return, or rather the *TD target*:

$$
V(s_t) \leftarrow V(s_t) + \alpha(R_{t+1} + \gamma V(s_{t+1}) - V(s_t)))
$$

The TD target is actually $R_{t+1} + \gamma V(s_{t+1})$. Essentially, we adjust *online* the actual expected reward, and hence, we adjust the value function at a specific state. 

# Difference between TD and MC

TD can learn *without* the final outcome and it can learn *before* knowing the final outcome. Still, there is a *bias-variance* tradeoff, where specifically the return $G_t$ is *unbiased* estimate of $v_{\pi}(s_t)$.

To be fair, also the true TD target is unbiased estimate, but the value at the following state is not the true value, hence there *is* bias.

Specifically, we know that Monte Carlo has high variance, zero bias, while TD has low variance, some bias. Monte Carlo is very simple to understand and use, while the TD algo is very simple to understand and use. 

Ultimately speaking, we know that the Monte Carlo method converges to the solution with minimum mean-squared error, which is the best fit to the observed returns

$$
\sum_{k=1}^K\sum_{t=1}^{T_k}(g_t^k - V(s_t^k))^{2}
$$
while the TD method converges to the solution with max likelihood Markov model.

TD exploits Markov property, while MC does not. TD is then more efficient in Markov environments, while MC is more effective in non-effective Markov environments. 