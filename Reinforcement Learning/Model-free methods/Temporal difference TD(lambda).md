
![Screenshot 2026-12-02 alle 15.44.24|397](../../Pictures/Screenshot%202026-12-02%20alle%2015.44.24.png)

So far we have seen the that Temporal Difference learning allows to compute an estimate of the expected return based on the value function in the future state. But why limiting only to one step?

Hence we can consider the so-called *n-Step return*, where n indicates the number of forward looking steps:

$$
\begin{aligned}
&n= 1 \quad &G_t^{(1)} = R_{t+1} + \gamma V(s_{t+1}) \cr
&n= 2 \quad &G_t^{(2)} = R_{t+1} + \gamma R_{t+2} + \gamma^{2}V(S_{t+2})\cr
&&\dots \cr
&n= n \quad &G_t^{(n)} = R_{t+1} + \gamma R_{t+2} + \dots + \gamma^{n-1}R_{t+n} + \gamma^{n}V(S_{t+n})
\end{aligned}
$$

So each possible G is the expected return from the n-step. Careful: we basically use only the n first returns, plus the value function at state $S_{t+n}$. 

Hence, we actually compute a weighted average of the n-step forward rewards, using *geometrically decaying* weights $(1-\lambda)\lambda^{n-1}$. We use geometric weights as they are memoryless, and we can compute with efficiency the average. TD(lambda) costs as much as TD(0):

$$
G_{t}^{\lambda} = (1- \lambda)\sum_{n=1}^{\infty} \lambda^{n-1}G_t^{(n)}
$$

(check yourself Forward-view and backward-view of TD(lambda)).