Pointers are useful for dynamic memory management, and the C++ language truly shines to allocate and free memory. The programmer is responsible to allocate and free memory directly at runtime, and pointers are made just for that. 

In the following, I will provide two programs, doing the same thing: printing something on screen, requesting an input, and then outputting the time required for me to write such command.

```C++
#include <iostream>
#include <string>
#include <chrono>

using Clock = std::chrono::system_clock;
using TimePoint = std::chrono::time_point<Clock>;
using Duration = std::chrono::duration<double>;

void without_pointers_implementation() {
    TimePoint start, end;
    Duration elapsed_second;
    std::string input;

    start = Clock::now();

    std::cout << "Print a word now: " << std::flush; 
    std::cin >> input;

    end = Clock::now();
    elapsed_second = end - start;

    std::cout << "It took " << elapsed_second.count() << " seconds." << std::endl;
}

int main() {
    without_pointers_implementation();
    return 0;
}
```

The implementation below does not use the object directly, and allows to fully control the memory in the code:

```C++
#include <iostream>
#include <string>
#include <chrono>

using Clock = std::chrono::system_clock;
using TimePoint = std::chrono::time_point<Clock>;
using Duration = std::chrono::duration<double>;

void with_pointers_implementation() {
    TimePoint *start, *end; // defining pointers pointing to the objects created by TimePoint.

    // we introduce here constructors, which are methods which 
    // have the same name of the class,
    // and they create an instance of the same object class

    Duration *elapsed_second = new Duration(); 
    std::string input;

    // The following won't work, because Clock::now() provides only a temporary object.
    // start = &(Clock::now());

    // Instead, we use the following:
    start = new TimePoint(Clock::now());
    
    // The reason is that the constructor of TimePoint takes an initializer as 
    // argument, and then creates a permanent TimePoint object from it.  

    std::cout << "Print a word now: " << std::flush; 
    std::cin >> input;

    end = new TimePoint(Clock::now());

    *elapsed_second = *end - *start;

    std::cout << "It took " << elapsed_second->count() << " seconds." << std::endl;

    delete start;
    delete end;
    delete elapsed_second;
}

int main() {
    with_pointers_implementation();
    return 0;
}
```

Where is the improvement? Please see [Heap and stack](../Memory%20management/Heap%20and%20stack.md)