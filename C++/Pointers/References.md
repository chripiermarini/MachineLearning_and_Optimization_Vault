Reference are a particular object that can be assigned to a certain variable. A reference is built in the following way:

```C++
int var = 5;
int& ref = var;
```

References are not pointers, cannot have a pointer as they do not have any addresses, and then they cannot be included into arrays or vectors (since they cannot have an index). They can use the same methods and attributes of the variables. They have a fixed type and object. Finally, a reference is assigned to one and only one variable, and they cannot be allocated to another variable. It is simply an alias of the variables. 

References are safer than pointers. Some useful applications are the following:

1) Parameters can be passed by reference. 
2) No unnecessary copying of large object, both as function parameters and loops.
