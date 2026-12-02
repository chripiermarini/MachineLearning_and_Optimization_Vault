
![[Screenshot 2026-12-02 alle 15.44.24.png|397]]

So far we have seen the that Temporal Difference learning allows to compute an estimate of the expected return based on the value function in the future state. But why limiting only to one step?

Hence we can consider the so-called *n-Step return*, where n indicates the number of forward looking steps:

$$ \begin{aligned}
&n= 1 \quad &G_t = R_{t+1} + \gamma V(s_{t+1}) \\
&n= 2 \quad &G_t = R_{t+1} + \gamma R(s_{t+1}) + \gamma^{2}V(S_{t+2})\\
&&\dots \\
&n= n \quad &G_t = R_{t+1} + \gamma R(s_{t+1}) + \dots + \gamma^{n}V(S_{t+n})
\end{aligned}
$$

So each possible G is the expected return from the n-step. Careful: we basically use only the n first returns, plus the value function at the $n+1$ return. 

Hence, we actually compute a weighted average of the n-step forward rewards, suing the *geometric* average. We use the geometric average as it is memoryless, and we can compute with efficiency the average. TD(lambda) costs as much as TD(0):

$$
G_{t}^{\lambda} = (1- \lambda)\sum_{n=1}^{\infty} \lambda^{n-1}G_t^{(n)}
$$
(check yourself Forward-view and backward-view of TD(lambda)).