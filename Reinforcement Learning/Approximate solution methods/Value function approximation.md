Tags:
- #reinforcement-learning 
- #value-function-approximation

Why do we want to do this? The idea is that in very *large* environment, the number of possible states might extremely high, or rather infinite (e.g. a robot moving in a 3D space). 

Hence, how can we scale up both prediction and control? 

We have had so far focused on *tabular methods*, meaning that we can map the action-state value function into a 2D mapping (state and action). 

The solution is **value function approximation**: the main idea is to use parametric function approximation to estimate $v_{\pi}(s)$ and fits it across the entire state space. Hence

$$
\hat{v}(s,\textbf{w}) \approx v_{\pi}(s)\\
\text{ or } \hat{q}(s, a, \textbf{w}) \approx q_{\pi}(s,a)\\
$$
What that function could be? Possibly, a neural network, and update the parameter w using MC or TD.

# Function approximators

There can be multiple candidate function approximators, e.g. linear combinations, neural network, decision trees, nearest neighbours, etc.

We want to focus only on *differentiable* function approximators. Furthermore, we require a training method that is suitable for **non-stationary**, **non-iid** data. This is not supervised learning, as the we are managing trajectories of states. 

There are two main methods:
- Incremental methods;
- Batch methods.

#### Stochastic Gradient Descent

Simple refresher on **SGD**: define $J(w)$ a differentiable function of parameter $\textbf{w}$. We define the *gradient* of $J(w)$ as the following

$$
\nabla_w J(\textbf{w}) = \left( dJ/dw_1 \dots dJ/dw_n\right)^T
$$
We introduced as this is the main method to compute the optimal estimate of the value function, by minimizing the following function:

$$
J(w) = \mathbb{E}_{\pi}\left[ (v_\pi(S) - \hat{v}(S,w))^2\right].
$$

Here, we are essentially trying to compute the optimal parameter w which minimize the difference between the true value function and the predicted value function based on $\textbf{w}$.
#### Feature vector

We represent the state by a *feature vector*, which is basically the collection of relevant information of the environment, which uniquely define the state of the agent (e.g. in a robot in the warehouse with limited batter and pickup requirement, we might have state = "x,y, battery, has_package" - the quadruple represents the features).

We introduced this concept since we want to represent value function by a linear combination of the features:

$$
\hat{v}(S, \textbf{w}) = x(S)^T\textbf{w} = \sum_{j=1}^{n}x_j(S)w_j 
$$
Through this method, we have an objective function which is quadratic (convex) in parameters $\textbf{w}$ 


$$
J(w) = \mathbb{E}_{\pi}\left[ (v_\pi(S) - x(S)^Tw)^2\right].
$$
As we know, local minima are global minima if the function is convex, and the update rule is also quite easy as the derivative w.r.t estimate of the action-state value function is basically just $x(S)$, which is the feature space itself.

The update is juts step size, times the prediction error times the feature space.
#### Table Lookup features

We might want to represent the feature space using *table lookup features*, which are vectors in which we have one element for each state, and an indicator function $\mathbb{1}(S = s_t)$ . In this way, we can have

$$
x(S) = \left(\mathbb{1}(S = s_1) \dots \mathbb{1}(S = s_n) \right)^T
$$

# Incremental prediction algorithms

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

# Control with value function approximation

We then can modify the policy iteration (divided in policy evaluation and policy improvement), and employ the *approximate* policy evaluation $\hat{q}( \cdot, \cdot, \textbf{w}) \approx q_{\pi}$.   

So the main step is to move from the single value function $v(s,\pi)$ to the action-value function approximation $\hat{q}$. 

The update of the parameter $\textbf{w}$ is similar to the one with the simple state-value function, substituting what we did with the action-value function.

$$
\Delta w = \alpha(q_\pi(S, A) - \hat{q}(S,A,  \textbf{w})) \nabla_w \hat{q}(S, A, \textbf{w})
$$
Like prediction, we must substitute a *target* for $q_\pi(S,A)$, and we can apply the same function as above for MC, TD and TD($\lambda$).

On a practical note: **bootstrapping** generally works for this kind of problem. Usually, Monte Carlo suffers from the fact that the variance of the rewards usually kills the estimation. TD works fine, but in general TD(0) might be too biased. Usually, TD($\lambda$) works better, but the lambda parameter must be selected optimally.

![Screenshot 2026-12-12 alle 09.51.08](../../Pictures/Screenshot%202026-12-12%20alle%2009.51.08.png)


Really useful is **Gradient Q-learning**.

# Batch Reinforcement Learning

So far, value function approximators are updated using simple gradient descent. It is simple and appealing, but not sample efficient, as it just uses one sample of 'experience' and then the data point is thrown away. 

We might want to employ also batches of data, and basically compute the optimal value function approximation using *experience* consisting of $<state, value>$ pairs:

$$
\mathcal{D} = \{\langle s_1, v_1^\pi \rangle, \dots, \langle s_T, v_T^\pi \rangle\}
$$

And basically we compute the optimal policy using **Least Squares**. We basically generate the dataset using experience, and then computing the Least Squares solution using the state, value pairs (maybe after modifying the order, as the data is not inherently i.i.d.). 

Check **DQN (Deep Q-Network)**.
#### Linear Least Squares Prediction

Maybe we want to use a linear function approximation, in a batch settings. In that case, we know that, at the minimum of $LS(w)$, the expected update must be zero, i.e. $\mathbb{E}_D[\Delta \textbf{w}] = 0$. After some simple calculation, knowing that the value function approx. is linear, we have 

$$
\textbf{w} = \left( X^TX\right)^{-1}X^Tv^\pi.
$$
(Closed form solution of the LS problem in batch settings: $X$ is the matrix whose rows are the feature vectors $x(s_t)^T$, and $v^\pi$ is the vector of targets.)

TD, MC and TD($\lambda$) can be used effectively in this instance, and actually the approach is called **Least Squares Policy Iteration (LSPI)**, as the policy evaluation is done by least squares Q-learning.
