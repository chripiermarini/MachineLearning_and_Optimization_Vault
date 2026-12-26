Tags:
- #reinforcement-learning 
- #reinforcement-learning-model 
- #model-free

We studied in [Model-free prediction](Model-free%20prediction.md) the techniques that allow us to understand value functions in future state in model-free scenarios. The idea now is to understand how to compute the optimal policy (behaviour) in this scenario.

There are two main paradigms:

1) *On-policy* learning, learning about policy $\pi$ from experience sampled from policy itself;
2) *Off-policy* learning from experience sampled from $\mu$ (in general, other agents).

As we saw in [Dynamic programming](../Dynamic%20programming/Dynamic%20programming.md), we alternated policy evaluation and policy improvement; we now do the same in model-free scenarios.

# Monte Carlo control

The policy iteration is now performed using Monte-Carlo policy evaluation. There then two problems:

1) As we are trying to be model-free, we cannot use the state-value function. Greedy policy improvement over $V(s)$ requires the model of MDP. The alternative is to use $Q(s,a)$. which is model-free, hence:

$$
\pi'(s) = \arg\max_a Q(S,a)
$$

2) There is an exploration issue, for which we do not guarantee to explore all the states. That is because we are acting greedily, hence in a scenario of limited choices, a first correct choice pushes us to choose the same action again. The other actions are never explored then. 

In order to avoid being stuck in the same point, we already saw the **$\epsilon$-Greedy Exploration**, for which all the $m$ actions are tried with non-zero probs, for which with probability $1-\epsilon$ we visit the greedy action, and with prob $\epsilon$ an action at random:

$$
\pi(a|s) = \epsilon/m + 1- \epsilon \text{ if best action } \epsilon/m \text{ otherwise.}
$$

It can be proven that *we always improve the policy by using the epsilon-greedy exploration* (proof on book).

So, for the Monte-Carlo exploration model, we would use *Monte-Carlo policy evaluation* as evaluation and *epsilon-greedy policy* as policy improvement. Of course, length of training is higher but at least asymptotically we explore each states.

##### What guarantees to compute the optimal policy? 

We need to make sure that policy is improved, but also we need to guarantee some exploration. For this, it exists a certain **GLIE** (Greedy in the Limit with Infinite Exploration) idea:

1) All state-action pairs are explored infinitely many times, hence $\lim_{k \rightarrow \infty}N_k(s,a) = \infty$ .
2) The policy converges on a greedy policy, hence $\lim_{k \rightarrow \infty} \pi_k(a|s) = \mathbb{1}(a = \arg \max Q_k(s, a'))$.

*To do this, we can just impose a decaying* $\epsilon$ *over time.*

In this scenario, the initial value of the *action-state value function* does not matter, but in the future we will see algorithms which are stochastic and hence the starting value actually matters.
###### Theorem

GLIE Monte-Carlo control converges to the optimal action-value.
# Temporal Difference learning

Lower variance, **online** and incomplete sequences, as we saw in [Model-free prediction](Model-free%20prediction.md). If we try TD learning instead of MC directly, we can improve our policy at every single step. 

This algorithm is called **SARSA.**
##### SARSA

The name comes from the fact that we use/are using all the elements around a reward at time $t+1$, meaning state, action, reward, next state, next action. We do that as we actually use an estimate of the action-value function at the current state and at the successor state:  

$$
Q(S,A) \leftarrow Q(S,A) + \alpha(R + \gamma Q(S',A') - Q(S,A))
$$

For every single time-step, we update the value function by applying one state of SARSA, and then we move to the policy improvement. Pseudocode for SARSA in main book.

Furthermore, it is proved that SARSA converges, given a sequence of stepsizes such that the sum of alphas is infinite but the sum of squared alphas is finite. Still, convergence properties are clearly to the policy employed.
##### n-step SARSA

Just like the previous version of Temporal Difference, we can also employ $n$-step SARSA, where we considered multiple forwarding steps to compute the value function at state $s_t$:

$$
\begin{aligned}
&n = 1 \quad &q_t^{(1)} = R_{t+1} + \gamma Q(S_{t+1}, A_{t+1}) \cr
&n = 2 \quad &q_t^{(2)} = R_{t+1} + \gamma R_{t+2} + \gamma^{2}Q(S_{t+2}, A_{t+2})
\end{aligned}
$$

Averaging all the $n$-step returns with weights $(1-\lambda)\lambda^{n-1}$ gives **SARSA($\lambda$)** (see below).

##### Forward-view SARSA

$$
Q(S,A) \leftarrow Q(S,A) + \alpha(q^{\lambda} - Q(S,A))
$$

where $q^{\lambda} = (1 - \lambda)\sum_{n=1}^{\infty}\lambda^{n-1}q^{(n)}$ 

##### Q-learning

Q-learning is on of the most used algorithms to perform off-policy TD control, and it is a slight modification from SARSA algorithm. Recall that the SARSA algorithm updates the value function at a specific state and action pair with a scaled sum of the reward taken plus the difference between the value function at next state and next action, minus the current state-action value function.

The Q-learning algorithm modifies this choice: specifically, it does not use $Q(S',A')$, but rather $\max_a Q(S',a)$. Hence, the $Q(s,a)$ update becomes the following:

$$
Q(S,A) \leftarrow Q(S,A) + \alpha \left[R + \gamma\max_{a}Q(S',a) - Q(S,A)\right]
$$
 
This simple modification directly approximates $q_*$ the optimal action-value function and dramatically simplifies the analysis of the algorithm and enables convergence proofs.

**Why is Q-learning an off-policy algorithm?**

The difference resides in *which policy appears in the target of the update*. SARSA, for its update, uses the actual action which we know will be choose in the subsequent state $S'$:

$$
q_{\pi}(s,a) = \mathbb{E}[ R + \gamma q_{\pi}(s',a') | A' \sim \pi(\cdot|s')].
$$

The above equation states that the action of the update is the action chose by the *behaviour* policy. In this case, the target policy is the actual behaviour policy, hence SARSA is on-policy.

On the other hand, the target policy which appears in Q-learning is the *greedy* policy, that is the policy that chooses the action at highest $Q(s,a)$ value:

$$
q_{*}(s,a) = \mathbb{E}[ R + \gamma \max_{a'}q_{*}(s',a')].
$$

This is the Bellman's equation: the target policy *is not* the behaviour policy. Hence, Q-learning is considered off-policy.

[Off-policy vs On-policy](Off-policy%20vs%20On-policy.md)