A pointer to `void` is a unique type of pointer which can be addressed of any data type variables. Meaning, we can first assign the `void` pointer to any object, but when we dereference it, we need to appropriately cast the pointer to match the type of underlying object. That is, if the addressed object is an `int`, and we create `void` pointer to it, first we cast the pointer as `int*`, and then we dereference the pointer to accesso the variable. So, for example, we have the following:

```C++

int Object = 10;

void* ptr = &Object; 

int object_value = *(static_cast<int*>(ptr));
```

Its main usage refers to the dynamic allocation of the memory. In particular, historical functions of memory management like `malloc()` or `calloc` returns a void*, since we do not know the type of the data we are allocating into the heap memory. Furthermore, `void*` allow to write functions that are able to accept any possible type.