C++ feature for which we are able to overwrite an existing function using the same name but different parameters or return type. This is very powerful but needs to be carefully managed as it may be confusing/dangerous.

```C++
#include <iostream>

int getSpeed(int distance, int time) {
    return distance / time;
}

// Overloaded, as we are now passing a double instead of an int
int getSpeed(double time) {
    return static_cast<int>(100 / time); 
}

double getSpeed(double distance, double time) {
    return distance / time;
}

int main() {
    int speedInt;

    // First version of the function, with two ints provided as args
    speedInt = getSpeed(100, 20);
    std::cout << "Speed is " << speedInt << std::endl;

    // Second version, now passing a double
    speedInt = getSpeed(23.9);
    std::cout << "Speed is " << speedInt << std::endl;

    // Third version, returning a double and storing it in a double variable
    double speedDouble = getSpeed(23.9, 17.6);
    std::cout << "Speed is " << speedDouble << std::endl;

    return 0;
}
```