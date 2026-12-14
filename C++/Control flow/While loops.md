While loops are control flow items which are used to identify sequences of commands to use until a certain condition is met. For example, we can scan through all the elements of an array through a `while` loop, which ends when reached the last element of the array (that is, when the iterator of the array reached the actual size of the array):

Code snippet below:

```C++
#include <iostream>
#include <vector>

int main() {
	std::vector<int> arr = {1,2,3};
	
	auto ptr = arr.begin();
	
	while (ptr < arr.end()) {
		std::cout << *ptr << std::endl;
		
		// the following technique works just fine
		//ptr +=1;
		
		// yet, it might be useful as well to sue the next function
		ptr = std::next(ptr, 1);
	}
	
	return 0;
}
```

Another way to define while loops is the following:

```C++
#include <iostream>

int main(){
	int i= 0;
	do{
		std::cout << i << std::endl;
		i++;
	} while (i < 5);
	
	return 0;
}
```

The main difference between these two ways of writing a while loop is that the second loop is confirmed to be executed at least once. 

### When to use a `do...while` loop

1. **Guaranteed execution**: Use a `do...while` loop when the code block must execute at least once, regardless of the condition. This is useful when initializing settings or displaying a menu.
2. **Implementing repeat…until loops**: If you are implementing an algorithm that requires the repeat…until behavior, we just saw how a `do...while` loop can help you easily implement it.
3. **Menus**: A `do...while` loop is ideal for displaying menus that should appear at least once, allowing the user to choose an option before re-checking the condition.