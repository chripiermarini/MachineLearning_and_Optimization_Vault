Tags:
- #Parametric-inference 

Maximum Likelihood Estimation (MLE) is one of the most widely used techniques to estimate model parameters. It function as follows:

Let $X_1, \dots, X_n$ IID with *pdf* function $f(x;\theta)$. The MLE estimation method requires to compute the parameters $\theta$ that maximises the *likelihood function*:

$$
L_n(\theta) = \prod_{i=1}^{n}f(x_i; \theta)
$$

The likelihood function is the joint density of the data, expect we treat it as a function of the parameter $\theta$.

Hence, $\hat{\theta} _{MLE} = \arg\max _{\theta} L _n(\theta)$.  

The overall idea is to compute the parameter of the parametric function such that the model fits the available data the most.

###### Examples

- For the Normal gaussian model $N(\mu, \sigma^2)$ , the $\hat{\mu} _{MLE} = \bar{X} _n$ and the $\hat{\sigma}^2 _{MLE} = \frac{1}{n}\sum _{i=1}^{n}(X _i - \bar{X} _n)^2$ (biased: it divides by $n$, not $n-1$)  
- For the Bernoulli distribution, $\hat{p} _{MLE} = \sum _{i=1}^nX _i/n$ 

Please check 