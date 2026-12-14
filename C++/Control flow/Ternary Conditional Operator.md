The ternary/conditional operator is a simple yet effective operator that allows to define distinct behaviours in case a certain boolean condition is True or False. It allows to define if statements behaviours in a compact way.

The condition is built as follows

```C++
#include <iostream>
#include <string>

using namespace std;

int main(){
	int number;
	
	cout << "Give me a number: " << flush;
	cin >> number;
	
	// ternary condition here
	string result = (number % 2 == 0) ? "even" : "odd";
	cout << "Result is " << result << endl;	
	return 0;

}
```

So the structure is simple:
`condition ? expression1 : expression2`

Generally speaking, a ternary operator works fine for compact if statements, and actually there can also be multiple choices:

```C++
int result = (choice == 1) ? 1 : (choice == 2) ? 2 : 0;
```

But it is not practical. For multiple choices selection, it is better to go with `switch`case.