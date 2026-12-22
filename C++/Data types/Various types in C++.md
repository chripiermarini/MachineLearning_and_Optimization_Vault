C++ integers are 32 bits wide. The implementation is usually `int` . 

We also have the `char` type (it is 1 byte, i.e. 8 bits, long). In this, we have a, b or escape characters like 

We have also specifiers, using signed and unsigned values. E.g. uint32 means unsigned integer 32 bits number.

Floating point numbers, using IEEE754 binary floating point. We use three specifiers. `float`, `double` and `long double`. These are increasingly more precise, but also more computationally expensive.

## Variables

variable are data storage units, which must be declared prior to being used, the declaration must specify a type and a name. 

Constant literals: 
- integer normal 123
- integer unsigned: 23U - much different one from the other!
- floating: 23.0f
- double 25.4 (no trailing)
- char: 'a', '\n' also '\0' (end of a string)
- strings; "Stringa con doppia virgoletta"
- boolean (True False, with 1 and 0 respectively).