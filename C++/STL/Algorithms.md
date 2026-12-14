Algorithms are special implemented procedure which can be used with every containers. Below a code snippet using both sort, find and count algorithms.

```C++
#include <iostream>
#include <vector>
#include <string>
#include <algorithm>

using Vector = std::vector<std::string>;

int main() {
    Vector items = {
        "potion",
        "shield",
        "sword",
        "shield"
    };

    // Sort the container alphabetically using std::sort
    std::sort(items.begin(), items.end());
    
    std::cout << "Sorted items:\n";
    for (const auto& item : items) {
        std::cout << item << "\n";
    }
    std::cout << "\n";

    // Find the first occurrence of "shield" using std::find.
    // std::find returns an iterator pointing to the element, or items.end() if not found.
    auto it = std::find(items.begin(), items.end(), "shield");

    // Check if the element was found
    if (it != items.end()) {
        // Calculate the index/position using std::distance from items.begin()
        // (Alternatively, you can also use pointer subtraction: it - items.begin())
        auto index = std::distance(items.begin(), it);
        
        std::cout << "Object found: " << *it << " at index " << index << "\n";
    } else {
        std::cout << "Object not found\n";
    }

    // Count the number of occurrences of "shield" using std::count
    int shield_count = std::count(items.begin(), items.end(), "shield");
    std::cout << "We have found " << shield_count << " shields.\n";

    return 0;
}

```