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
In Barto-Sutton the lecture ends at page 96. [Lecture video](https://www.youtube.com/watch?v=PnHCvfgC_ZA&list=PLqYmG7hTraZDM-OYHWgPebj2MfCFzFObQ&index=4) is at minute 34:21.

# Temporal Difference (TD) methods

