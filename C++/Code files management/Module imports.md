In order to import modules and classes which are defined in the library, the C++ programming language uses a more verbose way to do it. 

The are two necessary components to do so: the *header file* and the actual *implementation file*.

In the first file, the header, we keep the class definition, its methods an attirbute. For example we might have:

```C++
#pragma once //needed to make sure we import only once.
#include <vector> // Standard library

class GeneralClass {
private:
	int general_private_attribute;
public:
	void general_public_method();
};
```

The file would be called *General_file.hpp* . The extensions stands for header.

The actual implementation of the methods in the class is in the related *General_file.cpp*.

```C++
#include "General_file.hpp" // We don't use the <>, as it is not part of the system libraries 
#include <iostream>

void GeneralClass::general_public_method() {
	general_private_attribute = 42;
	
	std::cout << "Method called! Value of the private attribute: " << general_private_attribute << "\n";	
}

```

And then we have the main:

```C++
#include <iostream>
#include "General_file.hpp"

int main() {
    // Create an object (an instance) of GeneralClass
    GeneralClass my_object;

    // Call the public method
    my_object.general_public_method();

    return 0;
}
```

`#pragma once` is the modern way through which we can make sure that we compile a file only once - if it is included/imported in more than one file, it is only compiled once. 

Furthermore, it might be possible to include both implementation and declaration of classes and methods within the same header file, even though it is not best practice when working with other people.