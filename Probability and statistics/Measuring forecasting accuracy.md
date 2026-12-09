Tags:
- #statistical-inference 
- #probability-and-statistics 

Forecasting procedure can be evaluated using multiple different metrics, all of which that can have their strengths and shortcomings to be aware of. They also are divide into *scale-dependent metrics* and *percentage metrics*. 

All of the following metrics are based on the same foundation value, which is the *forecasting error*:

$$
e_t = y_t - \hat{y}_t,
$$
where $y_t$ is the actual value and the $\hat{y}_t$ is the forecasted value on time $t$.
# Scale-dependent metrics

Scale-dependent metrics provide an estimate of the forecasting error which is in the same scale of the value we are trying to forecast. They are usually easily interpretable because of this, but do not allow to to compare forecasting methods for number of units at different scale (e.g. forecasting for two time series of the same unit, where in one the order of magnitude is $10$ and another one is 1000).

The most widely used metrics are the following:

1) MAE, Mean Absolute Error: 
   $$
   \text{MAE}=\frac{\sum_{t = 1}^{T}|e_t|}{T}
   $$
   It represents the average error over all test data, computed in the same scale of the unit of measure. Minimising MAE will lead to forecasting methods that forecast the median. This metric treats all the errors linearly, so an error of 10 counts twice as more as an error of 5. MAE is not as sensitive as RMSE when outliers appear in our data. 
   
	-> In nutshell: same unit, error counted linearly, more stable when outliers appear.

2) RMSE, Root Mean Squared Error:
   $$
   \text{RMSE}= \sqrt{\frac{\sum_{t = 1}^{T}(e_t)^2}{T}}
   $$
   It represents the root of average of the squares of the error. Squaring the error implies two specific features: the metric function, if treated as a loss function, is differentiable at all points (and, with this structure, it is also convex) apart from cases in which all errors are zero, and large errors count more than in MAE.  For the same reason, outliers impact more than in MAE. 

Check the appendix for an explanation of why the first loss computes a forecast for the median, while the second for the mean.

# Percentage metrics

Percentage metrics express a statistic of the forecasting error in proportion of the unit of measure of our observations. Hence, the metrics are agnostic of the unit of measure, and can be used to assess forecasting capabilities also for different scales of the training data. The shortcoming comes from the fact that this scale depends on the values of our observation: if $y_t$ are close to 0, the numerical value of the metric might 'explode'.

1) MAPE, Mean Absolute Percentage Error: it is the average of the percentage error (meaning, the error with respect to the value of the observation), times 100:

$$
\text{MAPE} = 100/T \cdot \sum_{t=1}^{T}{\frac{|e_t|}{y_t}}
$$
As stated before, the metric is scale-independent, but it is important not to have values of  $y_t$ close to 0. Do not forgot the T outside, otherwise it is not a mean. As the underestimate are limited at 100%. it might penalize more the models that overestimate rather than the ones that underestimate. 

2) WAPE, Weighted Absolute Percentage Error, where the absolute percentage error of an observation $y_t$ is weighted by the value of the same $y_t$:
$$
\text{WAPE} = \frac{\sum_{t= 1}^T|e_t|}{\sum_{t=1}^{T}y_t}
$$
In this case, we are summing all the errors and then dividing by the sum of the observed values. The weight is specifically $y_t$ because the following applies:

$$
\text{WAPE} = \sum_{t=1}^{T} \left(\frac{y_t}{\sum y_t} \cdot \frac{|e_t|}{y_t}\right) = \sum w_t * \text{APE},
$$
where APE is the Absolute Percentage Error. 

Unlike **MAPE**, WAPE doesn’t **blow up** when individual actuals are near **zero** (common for slow-moving SKUs), and it lets **high-volume** items dominate — reflecting real demand. It stays defined as long as total demand isn’t zero, which makes it the **default** accuracy metric in demand planning.

### Appendix

*Why MAE targets the median and RMSE targets the mean?* 

The question is which constant forecast $c$ minimises the loss over the data $y_1, \dots, y_n$. For each loss function, differentiate with respect to $c$ and set the derivative to zero.

**Squared loss** (MSE, which has the same minimiser as RMSE):

```
d/dc Σ (y_i − c)² = −2 Σ (y_i − c) = 0   ⟹   c = (1/n) Σ y_i = mean
```

**Absolute loss** (MAE):

```
d/dc Σ |y_i − c| = −Σ sign(y_i − c) = #{y_i < c} − #{y_i > c} = 0
```

The derivative vanishes when half of the points lie above $c$ and half below, i.e. at $c$ = **median**. The function is not differentiable at the points $y_i$, so technically one uses the subgradient, but the result is the same.

Intuitively, under absolute loss every point "pulls" $c$ with constant force, regardless of how far away it is, and the majority wins. Under squared loss the force grows with the distance, so distant points pull harder and drag the minimiser towards them (the mean).

With $y = [1, 2, 100]$, the median is 2 and the mean is ≈ 34.3: optimising MAE ignores the outlier, while RMSE chases it.

In forecasting the same holds in its conditional version: a model trained on MAE estimates the conditional median of $y$ given the features, while a model trained on MSE estimates the conditional mean. Hence, with skewed or intermittent demand, optimising MAE can yield forecasts that are systematically lower than the mean, and this should be taken into account when comparing models.