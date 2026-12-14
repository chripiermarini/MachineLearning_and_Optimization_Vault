They are containers of heterogeneous data members. Structures are useful for implementing simple model. 

Let's an example:

```C++
#include <string>

enum class character_role{protagonist, antagonist, npc};

struct game_character{
	std::string name;
	int level;
	character_role role;	
};
```

As you can see, structure are containers of various data objects. Such objects can either be taken from standard library, custom libraries (like the classes in the enum above), or simple data types like int.

How do we use them?

```C++

int main(){
	game_character Christian; // We create an instance, and then we define 
	Christian.name = "Christian";
	Christian.level = 30;
	Christian.role = character_role::protagonist;
}
```

What is the difference between structures and classes then?

Very important difference, since both structs and classes can have attributes, methods, classes, constructors and deconstructors. To a compile, structs and classes are identical. The main difference lies in the default behaviour of members and methods:

- *structs* have public methods and members by default;
- *classes*, instead, have them all private.
