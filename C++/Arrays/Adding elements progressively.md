When adding elements dynamically over time, the approach depends entirely on whether you use a modern **`std::vector`** or a traditional **C-style array**.

1. **`std::vector` (Dynamic & Flexible):** The vector automatically manages memory. You use the **`.push_back()`** method to append new elements. For embedded or performance-critical systems, you can pre-allocate memory using **`.reserve()`** to avoid costly real-time reallocations.

2. **C-Style Arrays (Static & Fixed):** Traditional arrays (`int arr[10];`) have a fixed size determined at compile-time and **cannot** grow. To "add" elements progressively, you must declare a fixed buffer and use a **manual counter** to track how many slots are currently filled.

### Code Snippet

```C++
#include <iostream>
#include <vector>

int main() {
    // --- 1. MODERN C++: std::vector ---
    std::vector<int> dynamic_sensors;
    
    // Optional optimization for embedded systems: pre-allocate space
    dynamic_sensors.reserve(10); 

    // Add elements progressively
    dynamic_sensors.push_back(100);
    dynamic_sensors.push_back(200);
    dynamic_sensors.push_back(300);

    std::cout << "Vector size: " << dynamic_sensors.size() << std::endl;


    // --- 2. TRADITIONAL: C-Style Array with Manual Counter ---
    int static_buffer[10]; // Fixed maximum size of 10
    int count = 0;         // Tracks the current number of elements

    // "Add" elements logically
    static_buffer[count++] = 10; // Stores 10 at index 0, then count becomes 1
    static_buffer[count++] = 20; // Stores 20 at index 1, then count becomes 2
    static_buffer[count++] = 30; // Stores 30 at index 2, then count becomes 3

    std::cout << "Array current count: " << count << std::endl;

    return 0;
}
```