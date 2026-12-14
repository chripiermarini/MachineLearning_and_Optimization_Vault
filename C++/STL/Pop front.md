Removes the **first** element from the beginning of the container. _(Note: Make sure the container is not empty before calling)._

```C++
#include <deque>

std::deque<int> dq = {10, 20, 30};
dq.pop_front(); // dq is now {20, 30}
```