Inserts a new element at the **beginning** (head) of the container.



```C++
#include <deque>

std::deque<int> dq = {20, 30};
dq.push_front(10); // dq is now {10, 20, 30}
```