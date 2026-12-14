We saw in [Passing values to a function](../Functions/Passing%20values%20to%20a%20function.md) that it is possible that a function is provided a copy of the variable, a reference or a pointer of the value. It is therefore interesting to understand when to use which one. 

The rule of choice is actually kinda straightforward:

1) *Passing the variable* is hardly ever the right choice: a variable in the parameter creates ta copy of the original variable, which entails an higher requirements in terms of memory. Plus, the original variable is never modified, as variable created gets deleted as soon as the scope of the function ends. Might be useful when these variables are actually small sized vars, like `int`, `float`, `double`, etc.
   
2) *A reference* might be a good choice most of the time. A reference is non-other than an alias of the original variable, hence the original variable gets actually modified. It is also useful when the object passed inside the function are big in size, e.g. `vector<int>` or other composite objects.
    
3) A *pointer* is choice which is as valid as a reference most of the time. It does not create copies of the main variable, and the original object is actually modified by the function. The main difference between a `ref` and a `ptr` is the fact that a `ref` cannot be `null`. A reference is an alias of the original var, hence the var is mandatory. A `ptr` can be null (we might pass `nullptr`).

### Quick Comparison Table

|**Method**|**Syntax**|**What is passed?**|**Modifies original?**|**Can be null (nullptr)?**|
|---|---|---|---|---|
|**Pass by Value**|`void f(int a)`|A copy of the data|❌ No|No|
|**Pass by Reference**|`void f(int& a)`|An alias (safe reference)|✔️ Yes|❌ No (must always exist)|
|**Pass by Pointer**|`void f(int* a)`|A memory address|✔️ Yes|✔️ Yes (can be `nullptr`)|