Type aliases are very powerful concepts to improve readability of a code. It simplifies complex type definitions. It is used with the keyword `typedef`.

E.g. we can use:

```C++
typedef unsigned long Score;


/// hence , we can now use:

Score highScore = 0;
Score player_score = 0;
```

Type aliases with `using`.  It is preferred over typedef, as it is more versatile. 

```C++
using Score = unsigned long;

// Same as before
Score highScore = 0;
Score player_score = 0;
```

