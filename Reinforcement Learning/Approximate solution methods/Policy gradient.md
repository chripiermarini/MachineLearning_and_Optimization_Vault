The focus here is not working with value function, but rather to adjust the policy itself directly.

There are three main topics regarding this entire topic:

1) Finite-Difference Policy gradient
2) Monte-Carlo Policy Gradient
3) Actor-Critic Policy Gradient 

From [Value function approximation](Value%20function%20approximation.md), we knew that a specific action-state value function can be approximated or substituted by another function which can compute an estimate of the reward given a new reward - state pair which we haven't explored before.

In this new [Model-free control](../Model-free%20methods/Model-free%20control.md) approach, we will parametrize the policy, rather than the value function:

$$
\pi_{\theta}(s,a) = \mathbb{P}[a | s, \theta]
$$

#### Why is this important?

1) Value functions might be very complex and defined in very large scenarios, hence it might be very effective in high-dimensional or continuous action spaces. In usual value-based-RL we need to compute a $\max_{a}$, and this itself might be very expensive. 
2) Furthermore, they can have better convergence properties.  
3) Finally, they can learn stochastic policies. An example of valid stochastic policy is with rock-paper-scissors, where a uniform random policy is usually optimal (i.e. a Nash equilibrium). Furthermore, it is also very useful when solving a problem in a non-Markov decision process. 

As disadvantages though, they typically converge to local optimum instead than global optimum. Finally, evaluating a policy might be typically inefficient and high variance. 

#### Policy Objective Function

How do we measure the quality of a certain of a policy $\pi_\theta$? There might be three possible valid choices:

1) Using the start value, i.e. $J _{1}(\theta) = V^{\pi _\theta}(s _1) = \mathbb{E} _{\pi _{\theta}}[v _1]$ 
2) Using the average value
3) Using the average reward per time-step

#### Policy Optimization

How do we optimise with respect to the above objective function? 

*There might be some approach that do not use gradient*, like hill climbing, Nelder-Mead, Genetic algorithms. Still, in case of *possible usage of a gradient*, we can have a greater efficiency, using Quasi-Newton, Conjugate gradient, Gradient descent, etc.

# Policy gradient

Let $J(\theta)$ be any policy objective function. Policy gradient algorithms search for a *local* maximum in $J(\theta)$ by ascending the gradient of the policy, w.r.t parameters $\theta$:

$$
\Delta\theta = \alpha \nabla_{\theta}J(\theta).
$$

How do we compute such gradient? As we mentioned earlier there are three main methods:

1) **Finite difference**: very easy but also very naive, as we basically compute the function variation in a neighbourhood of a point, towards all possible directions:
   $$\frac{\partial J(\theta)}{\partial \theta_k} \approx \frac{J(\theta + \epsilon u_k) - J(\theta)}{\epsilon}, \quad u_k \text{ unit vector along dimension } k.$$
   Very easy, straightforward, but also computationally expensive. 
2) **Score function**: we now compute the gradient analytically, and assume that the policy is differentiable whenever it is non-zero. We now compute the following identity:
   $$\nabla_{\theta}\pi_{\theta}(s,a) = \pi_{\theta}(s,a) \cdot \frac{\nabla_{\theta}\pi_{\theta}(s,a)}{\pi_{\theta}(s,a)} = \pi_{\theta}(s,a)\nabla_{\theta}\log \pi_{\theta}(s,a).$$
In Machine Learning, the function $\nabla_{\theta}\log \pi_{\theta}(s,a)$ is quite known as *score function*.

#### Possible probabilistic policies

We will also se a **Softmax policy** as a running example, and weight actions using linear combination of features $\phi(s,a)^{T}\theta$. Hence, the probability of action is proportional to exponentiated weight

$$
\pi_{\theta}(s,a) \propto e^{\phi(s,a)^T\theta}
$$

The score function for this policy is basically the following

$$
\nabla _{\theta}\log\pi _{\theta}(s,a) = \phi(s,a) - \mathbb{E} _{\pi _{\theta}}[\phi(s,\cdot)]
$$

Another policy might be a **Gaussian policy**, which is natural in continuous action spaces. Mean is a linear combination of state features $\mu(s) = \phi(s)^T\theta$, but the policy itself is a Gaussian, i.e. $a \sim N(\mu(s), \sigma^2)$.


#### One-Step MDPs

Consider a simple class of *one-step MDPs*, i.e. a situation in which we start from a certain state $s \sim d(s)$ and terminate after only one time-step, with reward $r = R_{s,a}$. 

When now can compute the likelihood ratios to compute the policy gradient:

$$
\begin{align*}
J(\theta) &= \mathbb{E} _{\pi _\theta}[r] \cr
&= \sum _{s \in \mathcal{S}} d(s) \sum _{a \in \mathcal{A}} \pi _\theta(s, a)\mathcal{R} _{s,a} \cr
\nabla _\theta J(\theta) &= \sum _{s \in \mathcal{S}} d(s) \sum _{a \in \mathcal{A}} \pi _\theta(s, a)\nabla _\theta \log \pi _\theta(s, a)\mathcal{R} _{s,a} \cr
&= \mathbb{E} _{\pi _\theta}\left[\nabla _\theta \log \pi _\theta(s, a)r\right]
\end{align*}
$$

And how can we go to the multi-step MDP? We just substitute the reward with long-term value $Q^{\pi}(s,a)$. And hence, the policy gradient is the following:

$$
\nabla _{\theta}J(\theta) = \mathbb{E} _{\pi _\theta}[\nabla _{\theta}\log\pi _{\theta}(s,a)Q^{\pi _{\theta}}(s,a)]
$$

# Monte-Carlo Policy Gradient (REINFORCE)

Please see the full algorithm on the book. Still, the essence is direct:

1) Update the parameters by stochastic gradient ascent;
2) Using policy gradient theorem;
3) Using the return $v_t$ as an unbiased sample of the action-value function $Q^{\pi}(s_t, a_t)$, hence
   
   $$\Delta \theta = \alpha \nabla_{\theta} \log \pi_{\theta}(s_t, a_t)v_t$$
Still, the main disadvantage is that the Monte-Carlo policy gradient still has a high variance. We can solve this by using a *critic*.
# Actor - Critic methods

We use a critic to estimate the action-value function, hence we have 

$$
Q_w(s,a) \approx Q^{\pi_\theta}(s,a).
$$

Actor-critic algorithms maintain *two* sets of parameters:

1) A Critic, which updates action-value function parameters $w$;
2) An Actor, which updates policy parameters $\theta$, in direction suggested by critic.

The critic is solving basically a policy evaluation problem: how good is policy $\pi_\theta$ for current parameters $\theta$? The policy evaluation problem can be solved using one of the previous techniques studied before, like TD, MC or TD($\lambda$).

##### Reducing variance using a baseline

*Baseline* function are subtracted from the policy gradient, without changing the expectation. A good baseline is the state value function itself: $B(s) = V^{\pi_\theta}(s)$. Hence, we can re write the policy gradient using the *advantage function* $A^{\pi_\theta}(s,a)$:

$$
\begin{aligned}
&A^{\pi_\theta}(s,a) = Q^{\pi_\theta}(s,a) - V^{\pi_\theta}(s) \cr
& \cr
&\nabla_{\theta}J(\theta) = \mathbb{E}[\nabla_\theta\log \pi_\theta(s,a) A^{\pi_\theta}(s,a)]
\end{aligned}
$$

But then, how do we estimate the advantage function? Using, two approximators, one for the state-value function and another for the action-value function. 

Still, the most frequent variant is using the TD error $\delta^{\pi_\theta} = r + \gamma V^{\pi_\theta}(s') - V^{\pi_\theta}(s)$. This TD error is an unbiased estimate of the advantage function, so we can use the TD error to compute the policy gradient:

$$
\nabla _\theta J(\theta) = \mathbb{E} _{\pi _\theta}[\nabla _\theta \log \pi _\theta(s,a) \delta^{\pi _\theta}]
$$

Both critic and actor functions can be estimates at different time-scales, such as MC, TD, TD($\lambda$) or eligibility traces. 