Functions are the bare skeleton of any programming code. These are procedural blocks that return a value. Functions usually receive a fixed number of arguments, and the parameters take the values of their arguments. Functions may be global or members of a class. 

The anatomy of a function is the following; 

```C++

// return type - name - parameter list
int foo( int paramA, int paramB) {
	// function body
	return 0;
}
```

Parameters are always local variables, which are used only in the scope of the function itself. variables are allocated in the stack when function is called. 

The *signature* of the function is basically the function's unique identifier. It consists of the function's name and its parameter types. The return type is not part of the signature. The signature of a function must be unique within his scope. 

A function *declaration* introduces the function to the compiler. E.g.

`double foo(int paramA);`

The *definition* of a function contains the actual implementation of a function (i.e. what it does.)

A function *prototype* are function declaration without the body. Prototype often reside in the header file (which have extension `.h` and `.hpp`), and they are mandatory to be used when one wants to include a function within a module, using the `#include` directive.