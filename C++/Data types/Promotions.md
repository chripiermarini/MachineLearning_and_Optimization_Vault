Multiple types can be combine together when performing operations. Of course, strings or chars cannot be summed with `ints`, but when dealing with arithmetic operations, number can be summed one another. 

Of course, if numbers have different types (int, uint8_t, int32_t, etc.), arithmetic operations between those can still happen by the means of ****implicit arithmetic conversions****.

The compiler finds the 'bigger' type, c'est-a-dire the most precise type such that all the types of the variables are included (in our case, double). It converts them all into such higher type, and then it produces a value of such higher type. As an example:

```C++
double my_average(int a, int8_t b, uint32_t c) { //
	double result = (a + b + c) / 3.0;
	return result; 
}
```
