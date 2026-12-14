A function can return either built-in types, which are simple and direct. It can return pointers, which are useful for dynamic memory allocation and it can return references, which provide direct accesses. Finally, we can also return anything, in that case having `void`. 

Code snippet:

```C++

/// first code using references

#include <iostream>
#include <string>
#include <vector>

struct Player {
    std::string name;
    int score;
};

// Correct function using a pointer to track the top scorer
Player& findTopScorer(std::vector<Player>& players) {
    
    // Use a pointer to the first element as a starting point
    Player* topScorer = &players[0]; 

    for (auto& player : players) {
        if (player.score > topScorer->score) {
            topScorer = &player; // Assigning a pointer to a pointer (correct!)
        }
    }
    
    return *topScorer; // Dereference the pointer to return a reference (Player&)
}
```

(FYI understand difference between pointers and iterators)