
The namespace is literally as space of names, a logical container in which we group multiple identifiers. The most known *namespace* is clearly the *std* namespace, which stands for standard and identifies the standard namespace, in which we have most known functions like the ones involving I/O stream (e.g. *cin* and *cout*), math, etc.

If you could see inside the preprocessor compiler file, you could see that there is the following code:

```C++
namespace std {
	double sqrt(double x);
	double pow(double base, double exponent);

}
```

Which means that the `cmath` library includes these functions within the standard namespace, so that you can call them by declaring `std::sqrt`, and the compiler will know to use the sqrt function from the `cmath` library.