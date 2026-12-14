3 ways:

1) Passing the value directly inside the function;
2) Passing arguments as pointers, which can be riskier but is faster;
3) Passing the values as reference.

Example below:

```C++
#include <iostream>

void print_numbers(int a, int b) {
    std::cout << "a =" << a << ", b =" << b <<std::endl;
}

int square(int a) {
    a = a * a;
    return a;
}

// We use pointers - the trick is in the second line:
// We basically say "the a pointer will need to point to 
// the value pointed by b."
void swap_through_pointers(int* a, int* b){
    int temp_val = *a;

    *a = *b;
    *b = temp_val;
}

void swap_through_reference(int& a, int& b){
    int temp_val = a;

    a = b;
    b = temp_val;
}

int main(){
    int a = 9, b;

    // TODO: square
    b = square(a);
    print_numbers(a,b);

    // swapped, implemented using pointers
    swap_through_pointers(&a,&b);
    print_numbers(a,b);

    swap_through_reference(a,b);
    print_numbers(a,b);

}
```

When to use what? Please check the section [Variables, pointers or references](../Pointers/Variables,%20pointers%20or%20references.md)