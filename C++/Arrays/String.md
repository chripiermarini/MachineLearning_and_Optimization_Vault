String are provided by a class in the C++ language. Strings are object in the C++ then. 
To create them, we use the following code snippet:

```C++
#include <iostream>
#include <string>

int main(){
	std::string racer1 = "Speedy";
	std::string racer2 = "Lightning";
	std::string concatenate; // defined, created as concatenation of previous strings.
	
	concatenate = racer1 + racer2; // using operator overloading
	std::cout << "And the winner is " + concatenate << std::endl;
	return 0;
}
```

Strings can be concatenated easily using the [Operator overloading](../Class/Operator%20overloading.md).