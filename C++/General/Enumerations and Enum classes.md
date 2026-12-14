A list of named integer constants, which usually operate in the global scope. Furthermore, there is a limited safety type.

Enum Classes are strongly typed, they are also known as *scoped enums* or *strongly typed enums*. They are encapsulated within a class scope. 

E.g. on the usage

```C++
enum class asset_type {texture, sound, script};
```

And now you can reference them and cast them as you want. For example:

```C++
int asset_value;
asset_value = static_cast<int>(asset_type::sound); // enum classes need an explicit cast to int
```
