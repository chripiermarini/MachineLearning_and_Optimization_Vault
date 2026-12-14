If statements are used in a similar way they are done with Python: a block of code is executed only if a certain condition is met. An example below:

```C++

if (score > 100)
	std::cout << "Score is higher than 100" << std::endl;
	
if (score % 2) // if condition is True, the result is 0, which in C++ always means False!
	// a more readable way would have been simply 
	// if (score % 2 == 0)
	std::cout << "Score is odd" << std::endl;
else:
	std::cout << "Score is even" << std::endl;
```

Of course, we can use multiple conditions at the same time, e.g.

```C++
if (action != 'a' && action != 'b')
	std::cout << "Not a nor b" << std::endl;
```

Finally, simple if statements with boolean condition is done in the following way:

```C++
if (booleanCondition)
	std::cout << "Boolean condition is True" << std::endl;
```
