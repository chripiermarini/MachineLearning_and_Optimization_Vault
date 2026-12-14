Switch statements, similar to what is done in Java, are used to have multiple branches to go to when needed. Hence , instead of having repeated if statements based on one variable, we can use the following tool:

```C++
#include <iostream>

int main(){
	char operation = '+';
	
	switch (operation) {
		case '+':
			std::cout << "Plus!";
			/// NEED A BREAK HERE!
			break;
		case '-':
			std::cout << "Minus!";
			break; // without it, execution falls through to the next case
			
		// multiple cases
		case '*':
			std::cout << "Times!";
			break;
			
		// default case
		default:
			std::cout << "None of +, - or *!";
	}
	
	return 0;
}
```