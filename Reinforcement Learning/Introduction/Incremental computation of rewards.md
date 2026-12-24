Tags: #reinforcement-learning #first-chapter

Given a current value of performance 

$$
Q_{n} = \frac{R_1 + R_2 + \dots + R_{n-1}}{n-1}
$$

and the new reward $R_n$ at step $n$, computing the sum and then the average at each time step might be computationally expensive in terms of requirements. 

Hence, a simple idea would be to use the latest value of the performance $Q_n$ and then add incrementally the new value, using the following formula:

$$
Q_{n+1} = \frac{1}{n}\sum_{i=1}^{n} R_i = Q_{n} + \frac{1}{n}[R_{n} - Q_{n}].
$$

The general form of the above formula would be the following:

NewEstimate = OldEstimate + StepSize(Target - OldEstimate),

where the term (Target - OldEstimate) is the *error* in the prior estimate. 