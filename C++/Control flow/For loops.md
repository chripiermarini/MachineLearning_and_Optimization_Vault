For loops are snippets of code that are executed for a finite number of times (also, the max length is known - might be less due to the `break` condition). The writing of a for loop is the same as Java. 

The structure is always the same:

```C++
for (inizialization; condition; iteration) {
	// code to execute
}
```

Hence, the following:

```C++
#include <iostream>

int main(){
	int i = 0;
	for (; i < 5 ; i++) {
		std::cout << "Number: " << i << std::endl;
	}
	return 0;
}
```

Or the same way as 

```C++
#include <iostream>

int main(){

	for (int i = 0; i < 5 ; i++) {
		std::cout << "Number: " << i << std::endl;
	}
	return 0;
}
```

### Something cool: ranged for loops

The syntax is quite simple, and it is actually very similar to the usual for loops with ranges known in Python. You basically define an array/vector/list of elements, and loop along all the elements of that list. The `for loop` variable must be initialized as the elements of the array, of course.

An example below:

```C++
#include <iostream>
#include <vector>

int main(){
	std::vector<int> array = {1,5,6,99};
	
	for (auto i:array){
		std::cout << "Number: " << i << std::endl;
	}
	return 0;
}
```
