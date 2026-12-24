So far, value function approximators are updated using simple gradient descent. It is simple and appealing, but not sample efficient, as it just uses one sample of 'experience' and then the data point is thrown away. 

We might want to employ also batches of data, and basically compute the optimal value function approximation using *experience* consisting of $\langle \text{state}, \text{value} \rangle$ pairs:

$$
\mathcal{D} = \lbrace\langle s_1, v_1^\pi \rangle, \dots, \langle s_T, v_T^\pi \rangle\rbrace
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
