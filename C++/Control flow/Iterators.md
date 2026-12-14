Specific objects that are used to traverse through lists or other objects referring to contiguous arrays of data (e.g. `arrays`, `vectors`, etc. .

For example, given a generic vector object, the method `.begin()` is used to provide a iterator object pointing at the first element of the array.

E.g. 

```C++
std::vector<int> playerScores = {1,2,3};

std::vector<int>::iterator scorePtr = playerScores.begin();
```
