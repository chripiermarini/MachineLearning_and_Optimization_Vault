Tags:
- #reinforcement-learning 
- [Model-free prediction](../Model-free%20methods/Model-free%20prediction.md)

Important for the [Dynamic programming](Dynamic%20programming.md) and [Model-free prediction](../Model-free%20methods/Model-free%20prediction.md) models are the *bootstrapping* and *sampling* ideas, for which the first one involves an estimate (of the value function), while the second one samples an expectation.

First, to clarify:

1) *Bootstrapping* comes from the fact that the RL algorithm computes an estimate of the value function at a certain state, using **estimates** of the value function in a successor (or all successors) states.
2) *Sampling* comes from the fact that the RL algorithm computes an estimate of the value function at a certain state using **only one** sample from experience (we can say "using only one branch of the decision tree") from that given state. Then from that sample we can either take only the subsequent value function, or the entire sequence of values until the end of the episode.

The above description should then describe well the difference between TD, MC and DP:

1) [Dynamic programming](Dynamic%20programming.md) does bootstrap, as we are computing an estimate of the value function at one state using the estimates of the value functions at the successor state. It does not sample, as the estimate of the value function at one state is computed using a weighted sum of all the value functions computed at the successors states (the weights are transition probabilities). This requires the knowledge of the model, and hence it is not model free.
2) Monte Carlo prediction ([Model-free prediction](../Model-free%20methods/Model-free%20prediction.md)) does not bootstrap, as we are not computing the value function using the estimates of the successors value functions, but rather the actual return (as we are using the rewards until the end of the episode itself). Still, it does sample, as we are using only one branch of the decision tree (and not the information of all successors states).
3) Temporal Difference prediction ([Model-free prediction](../Model-free%20methods/Model-free%20prediction.md)) actually does bootstrap (as we are using an estimate of the successors state's value function) and samples (as we are using only one branch of the decision tree).