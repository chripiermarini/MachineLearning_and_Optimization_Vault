C++ supports default arguments inside the function signature, similarly to what is done in Python:

```C++
#include <iostream>
#include <string>

void createZombie(const std::string& name = "Zombie", int health = 100) {
    std::cout << name << " has " << health << " health points." << std::endl;
}

int main() {
    createZombie();              // Uses default arguments: "Zombie", 100
    createZombie("Crawler");     // Uses default health: 100
    createZombie("Runner", 150); // Uses provided arguments

    return 0;
}
```

Only point is that C++ does not support *keyword argument*, meaning that in the actual function declaration we must make sure the order of the arguments is correctly followed. A simple trick to 'suggest' which parameters is assigned to which value is the following:

```C++
int risultato = configuraRobot(
	/*velocita=*/ 100,
	 /*angolo=*/ 45.5,
	  /*attivo=*/ true
	  );
```