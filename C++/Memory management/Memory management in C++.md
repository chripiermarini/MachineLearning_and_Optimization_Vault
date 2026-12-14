Memory management in C++ is one of the most critical component of C++, and one area in which the language shines the most. 

C++ has multiple quality of life feature that allow to control specifically the memory usage of each variable declared. 

The most important method/function in this regard is the `sizeof()` function. This function returns exactly how many bytes each data type consumes. 

```C++
// example here
sizeof(char) // will print one byte.
sizeof(short) // will print 2 bytes
sizeof(int) // will print 4 bytes
sizeof(long) // will print 4 bytes - equal as before
sizeof(long long) //will print 8 bytes 
```

There is an important formatting rule that is mandatory to remember when using 