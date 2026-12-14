In the following section, we are going back to regression models, and we are going to address some potential issues that might arise when fitting the model into *badly-posed datasets* (i.e. datasets where the set of predictors/features is much higher than the number of dataset points). 

The aim is always to balance the bias-variance trade-off (introduced in [Foundations of Statistical learning](Foundations%20of%20Statistical%20learning.md), which arises when trying to fit a model to a dataset.

The following techniques might be applied to optimally select and tune models in order minimize the bias-variance tradeoff as much as possible. These will lead to better prediction accuracy first, and also better model interpretability later (as we can reduce the number of predictor used, and hence the assess the effect of each of the remaining ones more precisely).

In the following, I will describe the most relevant techniques to perform model selection:

1. [Predictor subset selection](../Model%20selection/Predictor%20subset%20selection.md)
2. [Model regularization](../Model%20selection/Model%20regularization.md)
3. [Dimension reduction methods](../Model%20selection/Dimension%20reduction%20methods.md)
4. [Hyperparameter tuning](../Model%20selection/Hyperparameter%20tuning.md)


