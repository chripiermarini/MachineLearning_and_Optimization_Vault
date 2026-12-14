Operations in C++ are multiple, and they can be applied in multiple areas. The following operators can be used:

```C++
// Arithmetic
+ , -, *, /, %(modulo - returning the remainder of integer division)
  
// Bitwise
& (and), | (or), ~(not), ^

// Logical
&& (and), || (or), !(not)

//Relational (like Python)

// Pointers-related
*(value of the pointer in the right), &(address of the value in the right), ->(don't know yet) 
```

Neat trick: one can have increment and decrement operators, in different orders.

The general way of writing this values is through the `++`  and `--` operators. They will either increase or decrease the variable by one. There is a difference between `++variable` and `variable++` though:

```C++
int var = 5;
int res = ++var; // first we increase var by one, then we will assign it.

int new_var = 9;
int new_res = new_var++; // first we assign, then we increase.
```

The compound assignment operators, usually used also in Python, are available in C++ as well. Hence, we might have:

```C++
int five = 5;
five -= 2; // now it is three
five += 3; // now it is six
five *= 2; // now it is twelve
```
