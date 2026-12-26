Pointers are special variables within a C++ program that contains memory addresses of a specific saved variable. Pointer can point to any data type (int, floats, chars, etc.). 

There are two very special types objects when managing pointers, which are `NULL` and `nullptr`. They are both historically used to have pointers pointing at them (and hence, pointing at nothing!). Main difference is on type safety: NULL is just the 0 integer value, while `nullptr` is actually a special value that has its own type, `std::nullptr_t`.

In order access a value pointed by a pointer, we need to dereference the pointer to access its data. Do not dereference pointer pointing at anything, as it will cause undefined behaviour, and then crash.


```C++

int a = 37; // variable initalized

int *ptr; // pointer created. In order to make sure it is clear it is a pointer, we add the asterisk before it.

ptr = &a; // In order to state that ptr contains the address of the variable 'a', we use the ampersen

```

Pointers are variable themselves! Hence, also pointers have their own memory address. 

![Pasted image 20261022101519](../../Pictures/Pasted%20image%2020261022101519.png)

Another full code snippet below:

```C++

// Let's play with int variables and pointers.

#include <iostream>

int main() {
int a = 37; // variable initialized
int *a_ptr; // pointer initialized

a_ptr = nullptr; // ptr pointing at nothing, for type safety.

a_ptr = &a; // ptr now contains the address of a.

// So, now we have a (variable), ptr (address of a)
// To access the value of the variable pointed by the pointer, it is 

std::cout << *a_ptr << std::endl; // thisl will print 37
std::cout << &a << std::endl; // this will print the address of a (the value stored in a_ptr).
std::cout << &a_ptr << std::endl; // this will print the address of pointer.
}
```

### The Dual Meaning of the Asterisk (`*`)

The language designers reused the exact same symbol (`*`) for two completely different operations. Here is how to tell them apart based on context:

#### 1. In a Declaration (Creating a Pointer)

When you write `int *ptr;` or `int *ptr = &a;`, the `*` is part of the **type definition**.

- **What it means:** It tells the compiler, _"Hey, `ptr` is not a normal integer variable; it is a **pointer** that holds the memory address of an integer."_
    
- _Tip:_ Many programmers like to write `int* ptr;` (attaching the `*` to the type `int` instead of the variable name `ptr`) to make it visually clearer that "pointer to int" is the type. Both `int *ptr;` and `int* ptr;` do the exact same thing to the compiler.
    

#### 2. In an Expression (Dereferencing a Pointer)

When you write `*ptr = 5;` or `std::cout << *ptr;` _after_ the pointer has already been created, the `*` acts as an **operator** (the dereference operator).

- **What it means:** It tells the computer, _"Take the address stored inside `ptr`, go to that location in the RAM, and give me (or change) the value stored there."_