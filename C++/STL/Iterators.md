In the STL, different types of data supports different types of access. Iterators are objects that enable to traverse containers in order, for either reading or writing. Iterators in the C++ STL are defined as templates. 

###### Pointers are a particular type of (random access) iterator.
An iterator have different types. We have the following types of iterators:

1) Input iterator;
2) Output iterator;
3) Forward iterator; 
4) Bidirectional iterator;
5) Random access iterator.

###### Input iterator
Read one-way, one-pass. It is pretty straightforward, being able to only read, moving forward, with one step at a time. 

###### Output iterator
Similar to the input iterator, write one-way, one-pass, moving forward one step at a time. The main difference is that it is only capable of writing. It is suitable for output streams

###### Forward iterator
Read/write one-way, multi-pass. Able to read and write, and only moves forward. Suitable for traversing singly linked lists.

###### Bidirectional iterator
Read and write capabilities, multi-pass, and move forward or backward. Doubly linked lists.

###### Random access iterator
Read and write anywhere, supporting multiple passes and able to access any element by index. The most powerful type of iterators. Suitable for vectors and arrays.

![Pasted image 20261030113522](../../Pictures/Pasted%20image%2020261030113522.png)

###### Important iterator functions
The most important functions that return iterators are definetely `.begin()` and `.end()`. The first function returns an iterator to the beginning of the container, while the second function return an iterator to the slot **past the last element** of the container. These two functions are available for all containers in the STL. 

There are two similar functions available, which are `.rbegin()` and `.rend()`. The first function returns an iterator to the last element of the container (which is the first element in the reverse container). The second function provide the iterator to the slot before the first element of the container. 

Code snippet

```C++
#include <iostream>
#include <vector>

int main() {
    // Initialize a sample vector of integers
    std::vector<int> numbers = {10, 20, 30, 40, 50};

    // ---------------------------------------------------------
    // 1. STANDARD (FORWARD) ITERATORS: begin() and end()
    // ---------------------------------------------------------
    // - begin() points to the first element (10).
    // - end() points to the theoretical element AFTER the last one.
    // - Incrementing (++it) moves forward from left to right.
    std::cout << "Forward iteration (begin to end):\n";
    for (auto it = numbers.begin(); it != numbers.end(); ++it) {
        std::cout << *it << " "; // Dereference 'it' to get the value
    }
    std::cout << "\n\n";

    // ---------------------------------------------------------
    // 2. REVERSE ITERATORS: rbegin() and rend()
    // ---------------------------------------------------------
    // - rbegin() points to the last element (50).
    // - rend() points to the theoretical position BEFORE the first element.
    // - Incrementing (++rit) moves backward under the hood (from right to left).
    std::cout << "Reverse iteration (rbegin to rend):\n";
    for (auto rit = numbers.rbegin(); rit != numbers.rend(); ++rit) {
        std::cout << *rit << " "; // Dereference 'rit' to get the value
    }
    std::cout << "\n";

    return 0;
}
```