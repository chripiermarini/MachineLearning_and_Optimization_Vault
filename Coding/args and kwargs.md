Tags:
- #coding 
- #best-practice
- #Python

`*args` and `**kwargs` are two important features of Python, which allow to write functions that accepts a variable number of arguments. Specifically:

1) `*args` gathers the extra positional arguments in a **tuple**:
 
```Python
	def somma(*numbers):
		return sum(numbers)
		  
	somma(1,2,3) # returns 6
	somma(3,5) # returns 8
```

2) `**kwargs` gathers the extra keyword arguments (passed with names) and puts them into a **dictionary**:

```Python
def crea_diz(**roba):
	print(roba)
	
crea_diz(name = 'Marc', age = 3) # prints the dictionary.
```


# How not to break *args

In a Python function call, the syntax determines how each argument is passed. By 'Python function call' we mean how the function call is written (with how many arguments if some of the arguments has a name, etc.).

If it is passed with a word, then it is considered *keyword*, otherwise is considered *positional*. Be mindful that we cannot specify keyword argument before positional arguments. 

The rule is always `funct(...positional..., ...keywords...)`.

In practice this means that if we defined the following function:

``` Python
def function(a, *args, c):
	print(a, args, c)

function(1, 2, 3, 4, c = 5)

# it will print 1 (2,3,4) 5
```

You cannot pass `args` by name, though. `*args` collects the extra positional arguments, i.e. those passed without a keyword and not assigned to any preceding parameter.