Vectors are dynamic sized containers, included in the STL. You don't need to predefine the size, and the memory is managed automatically for you. They are preferred to an array for these features.

Code snippet:

```C++
#include <iostream>
#include <string>
#include <vector>

int main(){
    std::vector<std::string> checkpoints = {"Start", "Forest"};

    checkpoints.push_back("Cave");

    checkpoints.push_back("Finish");

    std::cout << checkpoints.size() << std::endl; // this will print 4

    // Vectors have index notation as well, so one can access the elements of arrays through number

    std::cout << checkpoints[2] << std::endl; // this will print Cave

    // Also change the elements of the vectors.

    checkpoints[1] = "Dark Forest";

    std::cout << checkpoints[1] << std::endl; // It will print Dark Forest
}
```

**Using objects with vectors**

We can create vectors composed by different types of objects. An example below:

```C++

#include <vector>
#include <iostream>
#include <complex>

using ComplexNumber = std::complex<double>;

int main() {
	std::vector<ComplexNumber> points;
	
	points.push_back(ComplexNumber(3.5, 4.0));
	
	// get the real and imaginary part
	
	std::cout << points.begin()->real() << std::endl; // first real
	std::cout << (points.end() - 1)->imag() << std::endl; // last imaginary
}
```

As you can imagine, the `.begin()` and `.end()` methods provide iterators to the first element and to the slot *past* the last element, which is why we step back by one with `end() - 1`.