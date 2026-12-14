Generic programming is paradigm where data types are not specified in the implementation of code, but rather in its use. Generic programming is referred to Compile-Time polymorphism, as polymorphism resolved at compile time. This could be much more efficient than runtime polymorphism

A C++ template provides a framework for types in C++. Example

```C++
#include <iostream>

template <typename T>
int size_in_bits(T a) {
	return sizeof(a) * 8;
}

int main() {
	std::cout << size_in_bits(21) << std::endl;
	std::cout << size_in_bits('a') << std::endl;
}
```

The code snippet can work just fine with multiple different types of data provided in the function, and that is the power of templates.

We can also use Templates to define different classes. An example is in the code snippet below:

```C++
#include <iostream>

template <typename T>
class GameEntity {
public:
    GameEntity(T xPos, T yPos) : x(xPos), y(yPos) {}

    void printPosition() const {
        std::cout << "Position: (" << x << ", " << y << ")\n";
    }

private:
    T x;
    T y;
};

int main() {
    GameEntity<int> enemy(10, 20);
    enemy.printPosition();

    GameEntity<float> treasure(10.3f, 22.4f);
    treasure.printPosition();

    return 0;
}
```

In the code above, the data type did not matter. We could create an enemy with `int` position, or `float` position, since we have used a template to assign a generic type in the values provided in C++.