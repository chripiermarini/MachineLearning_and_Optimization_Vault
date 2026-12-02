Tags:
- #reinforcement-learning 
- [[Model free prediction]]

Important for the [[Dynamic programming]] and [[Model free prediction]] models are the *bootstrapping* and *sampling* ideas, for which the first one involves an estimate (of the reward), while the second one samples an expectation.

Monte Carlo does not bootstrap (as we are not estimating, we compute the actual discounted return) but samples. 
Dynamic programming bootstraps (as we want an estimate of the following state at each step), yet it does not samples (as we try all the possible states)
Temporal Difference samples and bootstraps.