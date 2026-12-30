# Machine Learning and Optimization Notes

My personal study notes on Machine Learning, Optimization, Reinforcement Learning, Probability and Statistics, and programming (Python and C++).

![Graph of the links between the notes, coloured by area](Pictures/vault-graph.svg)

Below, each area lists its main chapters, with a link to its full index. The books and courses the notes are based on are listed at the end.

The notes are organized in seven areas, each one with its own folder and README:

- [Linear algebra](Linear%20algebra/README.md)
- [Vector calculus](Vector%20calculus/README.md)
- [Classical Machine Learning](Classical%20Machine%20Learning/README.md)
- [Optimization](Optimization/README.md)
- [Reinforcement Learning](Reinforcement%20Learning/README.md)
- [Probability and statistics](Probability%20and%20statistics/README.md)
- [Coding](Coding/README.md)
- [C++](C++/README.md)

`Papers/` and `Pictures/` are kept at the top level and shared by all areas.
See also [How to read a paper](Papers/How%20to%20read%20a%20paper.md) for the paper-reading method.

> [!NOTE]
> A few disclaimers:
>
> - These personal notes are **purposely** written by hand. The only exception is the script that generates the graph of the Obsidian vault above, which was written with Claude's help. The notes may still contain errors, and I would appreciate any corrections.
> - The notes cover the topics I wanted to understand *deeply* since I started writing them in June 2026. Of course, this does not mean what is written is everything I know. For example, there are only a few notes on Optimization methods, even though I hold a Ph.D. in that field.
> - **Understanding ≠ knowing how to apply.** This repository only contains the theory. The deliberate practice that goes with it, both additional notes and code (such as Jupyter notebooks implementing these concepts), is kept in seperate private repos in my GitHub, and hence not included here 😄

# Topics

## Linear algebra

Area index: [Linear algebra](Linear%20algebra/README.md)

1) [Vector spaces and matrices](Linear%20algebra/README.md#vector-spaces-and-matrices)
2) [Analytic geometry](Linear%20algebra/README.md#analytic-geometry)
3) [Matrix decompositions](Linear%20algebra/README.md#matrix-decompositions)
   
## Classical Machine learning

Area index: [Classical Machine Learning](Classical%20Machine%20Learning/README.md)

1) [Introduction to the Statistical learning course](Classical%20Machine%20Learning/Main%20chapters/Introduction%20to%20the%20Statistical%20learning%20course.md)
2) [Foundations of Statistical learning](Classical%20Machine%20Learning/Main%20chapters/Foundations%20of%20Statistical%20learning.md)
3) [Linear regression](Classical%20Machine%20Learning/Main%20chapters/Linear%20regression.md)
4) [Classification](Classical%20Machine%20Learning/Main%20chapters/Classification.md)
5) [Model validation](Classical%20Machine%20Learning/Main%20chapters/Model%20validation.md)
6) [Model selection](Classical%20Machine%20Learning/Main%20chapters/Model%20selection.md)
7) [Tree-based methods](Classical%20Machine%20Learning/Main%20chapters/Tree-based%20methods.md)
   
## Mathematical optimization

Area index: [Optimization](Optimization/README.md)

1) [Convex optimization](Optimization/README.md#convex-optimization)
2) [Multi-objective optimization](Optimization/README.md#multi-objective-optimization)
   
## Reinforcement learning

Area index: [Reinforcement Learning](Reinforcement%20Learning/README.md)

1) [Introduction](Reinforcement%20Learning/Introduction/Reinforcement%20Learning%20overview.md)
2) [Markov Decision Processes](Reinforcement%20Learning/Markov%20Decision%20Processes/Finite%20Markov%20Decision%20processes.md)
3) [Dynamic programming](Reinforcement%20Learning/Dynamic%20programming/Dynamic%20programming.md)
4) [Model-free methods](Reinforcement%20Learning/Model-free%20methods/Model-free%20prediction.md)
5) [Approximate solution methods](Reinforcement%20Learning/Approximate%20solution%20methods/Value%20function%20approximation.md)
6) [Code](Reinforcement%20Learning/Code/Example%20of%20RL%20environment%20implementation.md)

## Statistics

Area index: [Probability and statistics](Probability%20and%20statistics/README.md)

1) [Prior and posterior distribution](Probability%20and%20statistics/Prior%20and%20posterior%20distribution.md)
2) [Normal distribution](Probability%20and%20statistics/Normal%20distribution.md)
3) [Maximum Likelihood Estimation](Probability%20and%20statistics/Maximum%20Likelihood%20Estimation.md)
4) [Convergence in probability](Probability%20and%20statistics/Convergence%20in%20probability.md)
5) [Homoscedasticity](Probability%20and%20statistics/Homoscedasticity.md)
## Technical notes

Area index: [Coding](Coding/README.md)

Here I gather notes regarding coding best practices, use of libraries, and in general, practical tips and findings from study.

1. [Technical notes from general machine learning exercises](Coding/Technical%20notes/Technical%20notes%20from%20general%20machine%20learning%20exercises.md) 
2. [Technical notes from unsupervised learning exercises](Coding/Technical%20notes/Technical%20notes%20from%20unsupervised%20learning%20exercises.md)
3. [Technical notes from simulation exercises](Coding/Technical%20notes/Technical%20notes%20from%20simulation%20exercises.md)
4. [Agentic coding](Coding/Technical%20notes/Agentic%20coding.md)
5. [Packaging and shipping code](Coding/Technical%20notes/Packaging%20and%20shipping%20code.md)

## C++

Area index: [C++](C++/README.md)

Notes from a C++ course (C++20): data types, control flow, functions, pointers and memory management, classes, and the Standard Template Library.

----
# List of resources

### Linear algebra

1) [Mathematics for Machine Learning](https://mml-book.github.io/book/mml-book.pdf)
2) [Introduction to Linear Algebra](https://github.com/sstd521/Introduction-to-Linear-Algebra-5th-Edition---EE16A/blob/master/Ed%205%2C%20Gilbert%20Strang%20-%20Introduction%20to%20Linear%20Algebra%20(2016%2C%20Wellesley-Cambridge%20Press).pdf) by G. Strang
3) [Matrix analysis](https://github.com/Kobe972/matrix-analysis/blob/main/matrix%20analysis.pdf) by R. Horn and C. Johnson

Very useful is the introductory section of the [Probabilistic Machine Learning: an Introduction](https://github.com/probml/pml-book/releases/latest/download/book1.pdf) book by Murphy

### Discrete mathematics

1) [Concrete mathematics: a foundation for comptuer science](https://seriouscomputerist.atariverse.com/media/pdf/book/Concrete%20Mathematics.pdf) by Graham, Knuth et al.
### Machine learning

1) [An introduction to statistical learning](https://www.statlearning.com/)
2) [The Elements of Statistical Learning](https://www.sas.upenn.edu/~fdiebold/NoHesitations/BookAdvanced.pdf)
3) [Hands-on Machine learning book](http://14.139.161.31/OddSem-0822-1122/Hands-On_Machine_Learning_with_Scikit-Learn-Keras-and-TensorFlow-2nd-Edition-Aurelien-Geron.pdf)
4) [Probabilistic Machine Learning](https://github.com/probml/pml-book/releases/latest/download/book1.pdf) by Murphy (also the Advanced topics book is recommended)
### Mathematical optimization

1) *Operations Research: Applications and Algorithms* (2004), by W. L. Winston (entry-level book)
2) *Algorithms for optimization*, Kochenderfer
3) _Network Flows_ by Ahuja, Magnanti and Orlin for Combinatorial Optimization
4) _Numerical Optimization_ by Nocedal and Wright for Continuous Optimization
5) _Nonlinear Programming_ (2016), by D. P. Bertsekas
6) [*Convex optimization* by Vandenberghe and Boyd](https://github.com/ShiqinHuo/Numerical-Optimization-Books/blob/master/Convex%20Optimization%20Boyd.pdf)
7) [*Multi-objective optimization* by Kalyanmoy Deb](https://books.google.lu/books?hl=it&lr=&id=N-1hWMNUa2EC&oi=fnd&pg=PR2&dq=multiobjective+optimization&ots=eFJBUq0M5Z&sig=xUqydfeGsRLYOzRoGNbViZRonEE&redir_esc=y#v=onepage&q&f=false)
### Reinforcement learning

1) [Reinforcement learning: an introduction (2nd Ed.)](http://incompleteideas.net/book/the-book-2nd.html)
2) _Dynamic Programming and Optimal Control_ by Bertsekas
3) [David Silver's Reinforcement Learning course for UCL](https://www.youtube.com/watch?v=2pWv7GOvuf0&list=PLzuuYNsE1EZAXYR4FJ75jcJseBmo4KQ9-) 
### Statistics
1) [All of Statistics - Wassermann](https://egrcc.github.io/docs/math/all-of-statistics.pdf)
### Coding notes and best practices
1) [The missing Semester of your CS education](https://missing.csail.mit.edu/)
2) *Clean Code* by Robert C. Martin and *Refactoring* by Martin Fowler
3) [The JAX official documentation](https://docs.jax.dev/en/latest/index.html)
### C++

1) [learncpp](https://www.learncpp.com/)
2) [cppreference](https://en.cppreference.com/)

