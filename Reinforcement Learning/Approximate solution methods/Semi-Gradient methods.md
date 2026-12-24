 Tags:
 - #reinforcement-learning 
 - #value-function-approximation 
 
 In the following document we will describe how generally *semi-gradient method* work.

  In principle, the approximated value function $\hat{v}_\pi(s, \textbf{w})$ is a differentiable function of $\textbf{w}$ for all $s \in \mathbb{S}$.  The weight vector $w$ is a column vector with a fixed number of real value components.  As we are updating $\textbf{w}$ a  each time step, we will indicate $w_t$ as its value at step $t$. 

Recall that we defined as **Prediction objective** the following quantity:

$$
\bar{\text{VE}} = \sum_{s \in \mathbb{S}} \mu(s) [ v_{\pi}(s) - \hat{v}(s,w)]^2.
$$

Hence, *Stochastic Gradient descent* methods usually try to update the weights using the direction that would most reduce the error on the example:

$$
\begin{gathered}
w_{t+1} = w_t - \frac{1}{2} \alpha\nabla[v_{\pi}(S_t) - \hat{v}(s,w)]^2 \cr
w_{t+1} = w_t -  \alpha[v_{\pi}(S_t) - \hat{v}(s,w)]\nabla\hat{v}(S_t,w_t) \cr
\end{gathered}
$$

where $\alpha$ is a positive step-size parameter. The derivative vector is the *gradient* of the approximating function w.r.t w.
#### The issue

We do not have the explicit closed form of the true $v_{\pi}(s)$, and hence we cannot compute the gradient with respect to the target. Still, we can derive the actual prediction (and not the target), and update the weights of value approximator using only the prediction. Since we are using only *part of the gradient*, we call the methods *semi-gradient methods*.

# How do we employ semi-gradient methods in practice?

In Sutton and Barto's book, the unknown true value $v_\pi(S_t)$ is replaced by a target $U_t$. The choice of $U_t$ depends on the RL algorithm we want to use. For example:

- **Monte Carlo** methods use the actual return, $U_t = G_t$. Hence, the weight update is

$$\mathbf w \leftarrow \mathbf w + \alpha\ [G_t - \hat v(S_t,\mathbf w)]\ \nabla \hat v(S_t,\mathbf w)$$

Since the target is the observed return and does not depend on $\mathbf w$ (no bootstrapping), these are true gradient methods, not semi-gradient ones.

- **Temporal Difference** methods bootstrap. In TD(0), $U_t = R_{t+1} + \gamma\ \hat v(S_{t+1},\mathbf w)$, so the target itself depends on $\mathbf w$. We nevertheless treat it as a constant and differentiate only the prediction, which gives a semi-gradient method:

$$\mathbf w \leftarrow \mathbf w + \alpha\ [R_{t+1} + \gamma\ \hat v(S_{t+1},\mathbf w) - \hat v(S_t,\mathbf w)]\ \nabla \hat v(S_t,\mathbf w)$$

For control, replacing $\hat v(s,\mathbf w)$ with $\hat q(s,a,\mathbf w)$ gives semi-gradient SARSA.