Queues and stacks are data structures that allow for fast insertion and deletion to the container, based on the logic. Queues apply a FIFO logic, while stacks apply a LIFO logic. Code snippet of how they work is below:

```C++
#include <iostream>
#include <queue>
#include <stack>
#include <string>

int main() {
    // FIFO (First-In, First-Out) logic for queue
    std::queue<std::string> eventQueue;

    eventQueue.push("Move forward");
    eventQueue.push("Collect Coin");

    // Process elements while the queue is not empty
    while (!eventQueue.empty()) {
        std::string curr = eventQueue.front();
        std::cout << "Performing event: " << curr << "\n";

        // Since eventQueue is a queue, pop() removes the front element,
        // which is the first one that was inserted (FIFO).
        eventQueue.pop();
    }

    // LIFO (Last-In, First-Out) logic for stack
    std::stack<int> number_stack;
    number_stack.push(2);
    number_stack.push(15);
    number_stack.push(26);

    while (!number_stack.empty()) {
        int new_curr = number_stack.top();
        std::cout << "Current number: " << new_curr << "\n";

        // Since number_stack is a stack, pop() removes the top element,
        // which is the last one that was inserted (LIFO).
        number_stack.pop();
    }

    return 0;
}
```