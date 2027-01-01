Tags: 
- #vector-calculus

Assume two functions $f$ and $g$, and their derivatives $f'$ and $g'$. The following rules can be applied to compute the differentiation of *composite functions*. 

1) *Product rule*, for which $(f(x) g(x))' = f'g + fg'$ 
2) *Quotient rule*, for which we have $\frac{f(x)}{g(x)} = \frac{f'(x)g(x) - f(x)g'(x)}{(g(x))^2}$ 
3) *Sum rule*, for which we have $(f(x)+ g(x))' = f'(x) + g'(x)$
4) *Chain rule*, for which $(f \circ g)' = (f(g(x)))' = f'(g(x)) \cdot g'(x)$ 

The last rule is the most important for the *backpropagation* rule. 