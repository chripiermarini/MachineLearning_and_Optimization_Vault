Pointers can point to any element of C++, arrays included. As arrays are collections of homogeneous data types, we need to define the pointer of the array with the same data type of the array. 

Hence we have the following behaviour:  

```C++
#include <iostream>

int main() {
int highScores[] = {1, 3, 5};

int* array_ptr = highScores; // the name of an array already works as a pointer to the array itself.

std::cout << "This prints the first value of the array: " << *array_ptr << std::endl;
std::cout << "This prints the third value of the array, using array notation: " << array_ptr[2] << std::endl;
}
```

Pay attention to the array notation use, where we have our pointer and we can access the elements of the pointed array directly from the pointer himself, using the square brackets. By using array notation, when writing `ptr[2]`, the compiler already knows how many steps to move forward in the contiguous array of data, in order to retrieve the exact variable. 

**Attention!**
The names of the arrays already act as pointers of the array itself. Hence, if we wrote

```C++
int* array_ptr = &highScores; 
```

It will cause a compilation error, as `highScores` acts as the address for an entire array block. While this is possible, it is done by defining a variable 

```C++
int (*array_ptr)[3] = &highScores;
```

Which is not how we defined the `array_ptr` in the first code snippet. But given that we have our pointer to the first element of the array, we can have 
```C++
int* ptr = array;
```
And hence `*ptr` provides the first element of the array.

Another point related to array notation with pointers pointing to the exact array: if we set 
```C++
int (*ptr)[3] = &arr;
```

The compiler creates a pointer which size is not equal to the data type referring to (in this case, 4 bytes as we have pointer to `int`), but instead is `4 x 3` bytes, as the pointer points at an array of 3 integers. Hence, if we do

```C++
std::cout << ptr[2]; 
```

It will cause an undefined behaviour, as the array notation will make the pointer move of `2 x 12` bytes forward. 
