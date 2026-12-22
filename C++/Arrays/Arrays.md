Arrays are collections of data, fixed in size, homogeneous (meaning, same data type) and contiguous in memory, meaning that data is stored in adjacent positions within the RAM memory. The size of an array cannot change after its declaration, but its elements can be modified.

Example here:

```C++
int enemies[3];

// indexed from 0 to n -1
enemies[0] = 2;
enemies[1] = 2; // assignment indexed-based
enemies[2] = 2;


// no lenght specified upfront: if defined at initilization, it is not needed.
float levelDifficulty[] = {1.0, 2.0, 6.0};

// auto cannot work with arrays, it needs to be specified upfront. 
```

A final nice feature of C++ is the possibility to define either a macro or a `const` variable immediately and use such integer numerical value to define the fixed size of the array. This way, we can change the sizes of multiple arrays in one point. 

Furthermore, instead of using `int`, we can make use of a specific data type tailormade for this task, which is actually [size_t data type](../Data%20types/size_t%20data%20type.md). Code snippet below:

```C++
const size_t NUMBER_OF_ENEMIES = 3;

int enemies[NUMBER_OF_ENEMIES];
```

So, in order to define arrays of a specific data type, you need to add the square bracket at the end of the variable name.