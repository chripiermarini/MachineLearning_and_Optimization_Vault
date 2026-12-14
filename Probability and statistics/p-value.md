Tags:
- #probability-and-statistics 
- #statistical-inference

One of the most powerful (and often confused) concept of hypothesis testing and statistical inference. 

Given an hypothesis testing, we are using the available sample of a certain distribution to evaluate a specific *null hypothesis*, against an alternative hypothesis. There are plenty of tests, each one measuring a certain hypothesis (same expected average, same distribution, etc.).

When we perform an hypothesis testing, we define a priori a certain level of significativity. The *confidence* of not rejecting when H0 is true is equal to 1 - significativity. The confidence is essentially the probability of avoiding Type 1 errors.   

The *p-value* is **the smallest level at which we can reject the Null hypothesis**. It is computed using a test statistic, which under the assumption of the null hypothesis, usually follows a known distribution ($\chi^{2}$ , Fisher, etc.).  

The graph that explains the decision is the following:

![Pasted image 20261203162002](../Pictures/Pasted%20image%2020261203162002.png)

1) If the p-value is smaller or equal than the significativity, the sign falls in the Rejection region. Hence, **we have evidence from the data distribution against the null hypothesis, and we reject it.** It basically represents the probability of such an extreme scenario can happen, given the null hypothesis is true. 
2) If the p-value is higher, the significativity level falls in the not rejection category: we cannot say anything against the null hypothesis. 

***! Careful !***

The p-value is not the probability of H0 true, given the data. 