Tags:
- #reinforcement-learning 
- #value-function-approximation

Why do we want to do this? The idea is that in very *large* environment, the number of possible states might extremely high, or rather infinite (e.g. a robot moving in a 3D space). 

Hence, how can we scale up both prediction and control? 

We have had so far focused on *tabular methods*, meaning that we can map the action-state value function into a 2D mapping (state and action). 

The solution is **value function approximation**: the main idea is to use parametric function approximation to estimate $v_{\pi}(s)$ and fits it across the entire state space. Hence

$$
\hat{v}(s,\textbf{w}) \approx v_{\pi}(s)\\
\text{ or } \hat{1}(s, a, \textbf{w}) \approx q_{\pi}(s,a)\\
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
Minuto 31:04