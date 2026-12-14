Type casting is a valuable technique that allows to define specific types to variables.

When you have a variable that you want to convert from one type, to another, you use (*new_type*)(variable). This uses the C-notation, while in C++ the way it is safer in terms of memory is by using the *static_cast<new_type>(variable)* keyword.

So for example, we might have

```C++
#include <iostream>
#include <cstdint> // required for int32_t

float x = -123.45f;
std::cout << static_cast<int32_t>(x) << std::endl; // will print -123
int32_t integer_x = x;
std::cout << static_cast<uint32_t>(integer_x) << std::endl; // will print 4294967173
```

This way, we can **PROMOTE** variables that in parts of the code that require a lower amount of memory. 

(The big number that comes from *uint32_t* comes from *Two's complement* for negative numbers:

In computer memory, integers are stored as binary bits using a system called **Two's Complement** for negative numbers:

- The number `+123` in binary (32-bit) looks like:`0000 0000 0000 0000 0000 0000 0111 1011`
    
- The number `-123` flips all the bits and adds 1, looking like:`1111 1111 1111 1111 1111 1111 1000 0101`
    

When you tell `static_cast<uint32_t>` to treat those exact bits as an **unsigned** integer, it no longer looks at it as a negative sign. Instead, it reads those leading `1`s as a massive positive value. Mathematically, it does:

$$\text{Max\_Uint32} + 1 - 123 = 4,294,967,296 - 123 = \mathbf{4,294,967,173}$$
)