They are values that will not change during execution, and they can be useful as parameters. They can be used as headings or as variables. 

An example in [Pre-processor and directives](../Code%20files%20management/Pre-processor%20and%20directives.md), we have the `#define <MACRO>` . But this is considered sometimes as a bad practices, and hence we actually prefer to sue the `const` [Qualifiers](Qualifiers.md). For example, we might have the following 

```C++
const int PLAYER_COUNT = 5;
```

This way, the declaration specify a type, and scope encapsulation is enforced (the variable cannot be accessed outside of the scope of the class).