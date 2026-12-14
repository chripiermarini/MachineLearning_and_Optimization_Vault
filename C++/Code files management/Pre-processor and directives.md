The preprocessor contains all the libraries that we want to include in the very beginning of the code, such that even before translating the underlying code, we import the functions. 

At the beginning of the code, we have the *directives*. Directives include everything needs to be included at the very beginning of the code.  

1) There are some special keywords which can be used after an hashtag, being for example `#include` that allow to use the functions and objects included in the main standard library of C++. For example `#include iostream` include all the main function of the standard library, like, for example, `std::cout`.  

2) Another well known directive is the `#define`.  This directive allows to provide to a specific variable a value globally, substituting all the 'calls' at the variable in-place. These variables are called ***macros***.

	Hence, for example we might have the following 

```C++
#include <iostream>
#define MAX_AMMO 500

int main(){
	int ammo = MAX_AMMO / 5;
	
	std::cout << "Number of ammo: " << ammo << std::endl; // prints 100
}
```

3) `#ifdef` is another directive which is actually used inside the code itself, not in the heading. `#ifdef MACRO` and `#endif` define the lines of code which are executed if and only if `MACRO` is actually defined in the heading of the file. Hence, for example we might have the following:

```C++
#include <iostream>
#define DEBUG

int main(){
#ifdef DEBUG
	std::cout << "Debugging." << std::endl; // prints only if DEBUG is defined
#endif
	return 0;
}
```