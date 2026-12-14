Qualifiers are keywords that specify additional properties or constraints on variables, functions and data types.

The most important qualifiers used are the following:

- **Constants**

Constants are used to declare variables that cannot be modified after their initial assignment. This is useful to define variables which values cannot change after initialization. E.g.

```C++
const int var = 3;
```

Attempting to modify this variable in any way will result in a compile error. Furthermore, this qualifier can also be used inside a function signature when defining a specific parameter:

```C++
#include <iostream>
#include <string>

void print_name(const std::string& name) {
		std::cout << "Player name: " << name << std::endl;
}

int main(){
	std::string name = "Christian";
	print_name(name);
	return 0;
}
```

- **Volatile**

The volatile keyword is used when dealing with multithreading or concurrency-involving programs. It basically tells the compiler to not optimize for this variable, as it may be changed by other values within the program or other threads.

```C++
volatile int enemyStatus;
```

- **Static**

Static is a crucial qualifier which involves the attribute of a specific class. when an attribute is static, it can be used and modified by other instances of a specific class. E.g.

```C++
#include <iostream>

class Enemy{
public: 
	static int enemyCount;
	
	Enemy(){
		++enemyCount; // When inserted into the constructor of a class,
					  // it increases the attirbtue value by one.
	}

	static void showEnemyCount() {
		std::cout << "Total Enemies: " << enemyCount << std::endl;
	}
};

int Enemy::enemyCount = 0; /// actual declaration, within the class we have the definition.

int main(){ 
	Enemy goblin;
	Enemy orc;
	Enemy troll; 
	
	Enemy::showEnemyCount(); // Output: Total Enemies: 3 
	return 0; 
}
```