Removes the **last** element from the end of the container. _(Note: Make sure the container is not empty before calling)._

```C++
#include <deque>

std::deque<int> dq = {10, 20, 30};
dq.pop_back(); // dq is now {10, 20}
```