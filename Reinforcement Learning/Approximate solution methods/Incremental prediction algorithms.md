We now have all the ingredients to compute the apply incremental online methods. In practice, we substitute a *target* for $v_{\pi}(s)$. 

The formal form of the update of the value-function approximator function is the following:

$$
\Delta w = \alpha(v_\pi(S) - \hat{v}(S_t, \textbf{w})) \nabla_w \hat{v}(S_t, \textbf{w})
$$

As we don't have the actual value, the model-free methods we have studied in [Model-free prediction](../Model-free%20methods/Model-free%20prediction.md) are adapted in the following way:

- In Monte Carlo prediction, we use the overall return at time $t$ (based on the successive rewards and state) to compute the parameter update:

$$
\Delta w = \alpha(G_t - \hat{v}(S_t, \textbf{w})) \nabla_w \hat{v}(S_t, \textbf{w})
$$

Even when using non-linear value function approximation, Monte Carlo evaluation converges to a local optimum. The specific is that $G_t$ is an unbiased estimate of the true $v_\pi$. 

- In TD prediction, we have use at each step the reward at that step plus the value of the value function at the successive step (i.e. the TD target is $R_{t+1} + \gamma \hat{v}(S_{t+1}, \textbf{w})$ ). Hence, we have the following:

$$
\Delta w = \alpha(R_{t+1} + \gamma \hat{v}(S_{t+1}, \textbf{w}) - \hat{v}(S_t, \textbf{w})) \nabla_w \hat{v}(S_t, \textbf{w})
$$

- In TD(lambda) prediction, we will use the $\lambda$-return.

$$
\Delta w = \alpha(G_t^{\lambda} - \hat{v}(S_t, \textbf{w})) \nabla_w \hat{v}(S_t, \textbf{w})
$$

We can always see that there is some kind of relationship between this and supervised learning, as we can match the single state and the return (biased or unbiased).