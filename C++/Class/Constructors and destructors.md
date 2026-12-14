They are important functions that are used to build and destruct an object.

*Constructors* initialize object, and constructors can be overloaded when different parameters are passed to him.

*Destructors* clean up resources, and they are called automatically - but defining them is optional yet encouraged.

Constructor is the only kind of function that does not define a return type, not even void. It always has the same name of the class it is constructing. Of course, we can also build different overloaded classes based on the provided values.

Code snippet:

```C++
#include <string>
#include <vector>

using Vector = std::vector<std::string>;

class Inventory{
public:
    // Constructor
    Inventory(){
        capacity = 10;
        items = new Vector(); // always new, creates object and provide the pointer.
    }

private:
    int capacity;
    Vector* items;
};
```

The one above is the usual way of defining a constructor, but there is also a simpler way 

```C++
class Inventory{
public:
	// Member initializer list: capacity is initialized before the body runs
	Inventory() : capacity(10){
		items = new Vector(); 
	}

private:
	int capacity;
	Vector* items;
};
```

If we want to create an overloaded constructor, where the value of the capacity is provided when initializing the object, we can do the following:

```C++
class Inventory{
public:
	
	Inventory(int capacity_i) : capacity(capacity_i){
		items = new Vector();
	}

private:
	int capacity;
	Vector* items;
};
```

Now we do have two different `capacity` variables in the constructor class. In order to avoid the ambiguity between the capacity member of the instance of the class, and the capacity value provided when instantiating an object of the class, we can use `_i`.  It is not mandatory, but it is a best practice.

A *destructor* on the other hand is called when the object of class inventory is actually deleted. When called, all other objects which are created when instantiating the class - in order to avoid memory leaks.

For example, the class `Inventory` from above creates a container object called `items`. When the Inventory instance is destroyed, we need to destroy the associated `items`. To do this, we do the following:

```C++
#include <iostream>
#include <vector>
#include <string>

class Inventory {
public:
	Inventory(int capacity_i): capacity(capacity_i) {
		items = new std::vector<std::string>(); 
	}
	
	/* Destructor */
	~Inventory(){
		delete items;
	}

private:
	int capacity;
	std::vector<std::string>* items;
};
```