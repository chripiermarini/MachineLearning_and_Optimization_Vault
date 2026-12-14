There are two possible ways of writing functions in a C++ program. The main way (and the one that actually allows to have a glimpse of how function imports work:

```C++
#include <iostream>
#include <string>

/// Function prototypes (declarations)
// Must be declared before they are used
std::string getPlayerName();
int calculateScore(int baseScore, int multiplier);
void displayScore(const std::string& name, int score);

int main() {
    std::string playerName = getPlayerName();
    int score = calculateScore(75, 2);

    displayScore(playerName, score);

    return 0;
}

// Function actual implementations
std::string getPlayerName() {
    return "Alex";
}

int calculateScore(int baseScore, int multiplier) {
    return baseScore * multiplier;
}

void displayScore(const std::string& name, int score) {
    std::cout << "The score of " << name << " is " << score << std::endl;
}
```