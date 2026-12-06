Tags:
- #coding 
- #best-practice
- #Python

`*args` and `*kwargs` are two important features of Python, which allow to write functions that accepts a variable number of arguments. Specifically:

1) `*args` gathers the extra positional arguments in a **tuple**:
 
```Python
	def somma(*numbers):
		return sum(numbers)
		  
	somma(1,2,3) # returns 6
	somma(3,5) # returns 8
```

2) `**kwargs` gathers the extra positional arguments with names and puts them into a **dictionary**:

```Python

def crea_diz(**roba):
	print(roba)
	
crea_diz(name = 'Marc', age = 3) # prints the dictionary.
```