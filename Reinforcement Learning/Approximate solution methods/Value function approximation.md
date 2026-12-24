Tags:
- #reinforcement-learning 
- #value-function-approximation

Why do we want to do this? The idea is that in very *large* environment, the number of possible states might extremely high, or rather infinite (e.g. a robot moving in a 3D space). 

Hence, how can we scale up both prediction and control? 

We have had so far focused on *tabular methods*, meaning that we can map the action-state value function into a 2D mapping (state and action). 

The solution is **value function approximation**: the main idea is to use parametric function approximation to estimate $v_{\pi}(s)$ and fits it across the entire state space. Hence

$$
\begin{gathered}
\hat{v}(s,\textbf{w}) \approx v_{\pi}(s)\cr
\text{ or } \hat{q}(s, a, \textbf{w}) \approx q_{\pi}(s,a)\cr
\end{gathered}
$$

What that function could be? Possibly, a neural network, and update the parameter w using MC or TD.



Related topics:
- [[Function approximators]]
- [[Incremental prediction algorithms]]
- Control with value function approximation (to be written)
- [[Batch Reinforcement Learning]]
- [[Semi-Gradient methods]]