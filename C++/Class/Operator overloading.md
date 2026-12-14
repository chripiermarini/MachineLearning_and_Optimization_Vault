Operator overloading is the mechanism through which it is possible to modify the behaviour of the standard operator of C++ (meaning, +, -, <<, etc.) with different types of classes and personalised structures. 

For example, the `+` operator, when used with two numbers (float, doubles, int, etc.) provides the sum of the two number (possibly promoting one variable to an higher precision variable - e.g. `int` to `double`). Yet, when used on two strings, it concatenates them, providing a string composed by the two strings together. 

An example on robotics:

```C++
struct Vettore2d {
	float x;
	float y;
	
	Vettore2d operator+(const Vettore2d& altro) const {
		return Vettore2d{x + altro.x, y + altro.y};
	}
};
```

In this way, we can apply the sum operator between vector in a very clean way:

```C++
Vettore2d risultante = vettore1 + vettore2;
```

On top of this, we know that the operators that can be overloaded might be the addition, subtraction, or even the `[]` operator.

```C++
#include <iostream>
#include <vector>
#include <string>

class Inventory {
public:
    // Constructor that accepts capacity and initializes members
    Inventory(int capacity_i) : capacity(capacity_i), items() {
        // 'items' initializes itself and is empty, no need to use 'new'
    }

    // Overload operator += to add items
    void operator+=(const std::string& item) {
        // Note: we use dot (.) instead of arrow (->) because items is not a pointer
        if (items.size() < static_cast<size_t>(capacity)) {
            items.push_back(item);
            std::cout << item << " added." << std::endl;
        } else {
            std::cout << "Inventory is full!" << std::endl;
        }
    }

    // Overload operator [] to access items by index
    std::string operator[](int index) {
        if (index < 0 || index >= static_cast<int>(items.size())) {
            std::cout << "Index out of range." << std::endl;
            return ""; // Fallback return for out-of-bounds access
        } else {
            return items[index];
        }
    }

private:
    int capacity;                    // Max capacity of the inventory
    std::vector<std::string> items;  // Standard vector (no asterisk, no pointer)
}; 

int main() {
    Inventory myInv(3); // Create an inventory with capacity 3
    
    myInv += "Sword";
    myInv += "Shield";
    
    std::cout << myInv[0] << std::endl;
    
    return 0;
}
```