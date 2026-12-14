The *auto* keyword automatically detects the type of a variable based on the value that you assign to it. 

It helps with readability, and avoiding repeating types, especially for long and complex types. Auto only works when you initialize the variable when declaring it, which means the following:

```C++
auto x = 5;
x = 10; // it is good, auto assigned at compile time int type
x = 9.99; // Compiles, but x stays an int: 9.99 is truncated to 9
```

The assignment happens at compile time. 