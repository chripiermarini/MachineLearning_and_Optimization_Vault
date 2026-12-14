In C++, array and vector elements are stored in contiguous memory blocks. You can access any element dynamically by adding an offset to a pointer using the syntax **`*(ptr + index)`**.

The compiler automatically scales the offset based on the size of the data type (`sizeof(T)`), so you only need to specify the logical position index. Note that bracket notation (`ptr[i]`) is just convenient syntactic sugar for `*(ptr + i)`.

### Code Snippet

C++

```
#include <iostream>
#include <vector>

int main() {
    std::vector<int> numbers = {10, 20, 30, 40, 50};

    // Get a raw pointer to the start of the vector's memory
    const int* ptr = numbers.data();

    // Accessing elements using pointer arithmetic
    std::cout << "First element (index 0): " << *ptr << std::endl;           // *(ptr + 0)
    std::cout << "Third element (index 2): " << *(ptr + 2) << std::endl;     // *(ptr + 2) -> 30
    
    // Bracket notation is identical to pointer arithmetic
    std::cout << "Fourth element (index 3): " << ptr[3] << std::endl;        // Same as *(ptr + 3)

    return 0;
}
```