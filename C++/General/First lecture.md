C++ is a case sensitive programming language, hence it is important to have clear that variables need to be aligned with this standard.

An example of a code in C++ is the following:

```C++ 

#include <iostream> 

/* 
This is my first program!
*/

int main(){ // single line comment

    std::cout << "Forza Lazio" << std::endl;
    return 0;

}
```

1. The first part is the **pre-processor**, which is executed by the code no matter what. The *iostream* library it is part of the C++ standard library, and it contains numerous existing instruments within C++ environment. 
2. Then we have our entry point, which is the **main** function, which always returns an int type value. Indentation is also important as well.
3. `cout` means character output.  It is a specific object which lives within the namespace `std`. 
4. The operator `::` it is called scope *resolution operator*, and it takes the function name directly from the standard namespace. It is used to call the function defined after the operator, in order not to confuse it with other methods which might have the same name.
5. Then `std::cout` includes "Forza lazio" within the output stream, in order to show it on terminal. 
6. The insert within the external stream of output is done via the insert operator called `<<`
7. Finally, `std::endl` closes the external stream of output, adding also a line.  Flushes the buffer, and everything that is included in the standard stream is printed. 
8. The code above also includes both *docstrings* and *single line comments*.

Further details:

1) The command prompted at the very beginning of the module is 
2) Functions have a specific *signature*. Functions are defined with a specific return type, name and parameters (in this order).
3) The commands included in the curly brackets are part of the *body* of the function. 
4) Returning 0 is usually used to specify that a code has performed correctly.

Finally, we can also have the following two arguments:

```C++

#include <iostream>

int main(int argc, char* argv[]) {
	std::cout << "Hello world." << std::endl;
	return 0;
}
```

In the above script, we also have other two parameters, defining a command line executable. In this case, we have the following:

1) `argc` is an integer that represents the number of args 
2) `argv[]` is an array of C-style string representing these arguments.

There exists multiple type C++ keywords, referring for example to variables types (`int`, `str` , etc.). Furthermore, remember hat C++ is a case sensitive programming language.

Look at STL.