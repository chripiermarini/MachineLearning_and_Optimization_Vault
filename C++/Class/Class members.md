```C++
#include <iostream>
#include <vector>
#include <string>
#include <algorithm>

using String = std::string;
using Vector = std::vector<String>;

class Inventory {
public:
    // Constructor (essential to initialize the vector pointer and capacity)
    Inventory(int maxCapacity) : capacity(maxCapacity) {
        items = new Vector();
    }

    // Destructor to free dynamically allocated memory
    ~Inventory() {
        delete items;
    }

    /* METHODS */
    
    // Add an item to inventory
    void addItem(const String& item) {
        // Fixed condition: size must be less than capacity to add items
        if (items->size() < capacity) {
            items->push_back(item);
        } else {
            std::cout << "Inventory is full, cannot add " << item << std::endl;
        }
    }

    // Remove an item from inventory
    void removeItem(const String& item) {
        // Use std::find to locate the specific item in the vector (begin, end, target)
        auto it = std::find(items->begin(), items->end(), item);

        // If found (iterator is not end), erase the item
        if (it != items->end()) {
            items->erase(it);
        } else {
            std::cout << "Item " << item << " not found in inventory" << std::endl;
        }
    }

    /* GETTERS */
    
    String getItem(int index) const {
        // Fixed condition: index must be greater than or equal to 0
        if (index >= 0 && index < items->size()) {
            return (*items)[index];
        } else {
            return "Index out of bounds";
        }
    }

    // Get number of items in the inventory
    int getItemCount() const {
        return items->size();
    }

    /* DISPLAY */
    
    void displayInventory() const {
        std::cout << "Inventory: [";
        for (size_t i = 0; i < items->size(); i++) {
            std::cout << (*items)[i];
            if (i < items->size() - 1) {
                std::cout << ", ";
            }
        }
        std::cout << "]" << std::endl;
    }

private:
    Vector* items;    // Pointer to a vector of items
    int capacity;     // Max number of items allowed
}; // Always remember that we need a semicolon at the end of a class definition

int main() {
    Inventory myInventory(3);

    myInventory.addItem("Sword");
    myInventory.addItem("Shield");
    myInventory.displayInventory();

    myInventory.removeItem("Sword");
    myInventory.displayInventory();

    return 0;   
}
```

The above class include constructors, destructors, etc.

One quick point regarding the attributes of a class: please remember that we cannot impose constraints on the attributes. Hence, if we want to maintain some constraints on the attributes, we need to use specific private function for this. 

For example, we might have the following:

```C++
#include <iostream>
#include <cstdint>
#include <vector>
#include <string>
#include <utility>
#include <algorithm> // Required for std::clamp


class Person {
public:
    Person(const std::string& name, float energy, float happiness, float health)
        : name(name), energy(energy), happiness(happiness), health(health) {}

    void Eat(float calories) {
        energy += (calories * 7.0 / 200.0);
        ClampAttributes();
    }

    void Play(float minutes) {
        happiness += minutes / 2.0;
        energy -= minutes / 3.0;
        ClampAttributes();
    }

    void Sleep(float hours) {
        energy += hours * 3.75;
        health += hours * 2.5;
        ClampAttributes();
    }

    float GetEnergy() const {
        return energy;
    }

    float GetHappiness() const {
        return happiness;
    }

    float GetHealth() const {
        return health;
    }

private:
    void ClampAttributes() {
        health = std::clamp(health, 0.0f, 100.0f);
        energy = std::clamp(energy, 0.0f, 100.0f);
        happiness = std::clamp(happiness, 0.0f, 100.0f);
    }

    std::string name;
    float energy;
    float happiness;
    float health;
};
```