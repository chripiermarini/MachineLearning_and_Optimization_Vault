
![Pasted image 20261023094706](../../Pictures/Pasted%20image%2020261023094706.png)

C++ allows for direct control over memory, which both an opportunity and a responsability at the same time, and pointers play a crucial role to manage memory effectively over time. To do so, it is mandatory to fully understand the memory model of a C++ program, which are the stack and the heap. 

The *stack* is a region of memory which addresses, automatic variable and function parameters are stored. It is ordered as a LIFO logic (last-in, first-out). It is limited in size, while also being fast and efficient at the same time. When too many values are stored inside the stack, you can end-up with the infamous **stack overflow**. 

The *heap* is a larger area of the memory model of C++, which is used for dynamic memory allocation. Unlike the stack, memory on the heap is dynamically managed. Memory on the heap can be allocated using the `new` operator (used in the examples in [Pointers and Objects](../Pointers/Pointers%20and%20Objects.md)), and deallocated using the `delete` keyword. The heap is used to create objects and data structures that persist beyond the scope of a function. 

**What are the risks with manually allocated memory?**

- Memory *leaks*, which appear when manually allocated memory is not properly deallocated using the `delete` operator. In those instances, objects are created and 'stored' in the heap, leading to increasing requests of memory. If not deallocated, such memory leaks can cause slow downs or even computer crashes, as the available memory can be exhausted as well. 
- When memory is deallocated, we still have the pointer wandering, or actually *dangling*. Accessing the dangling pointer, of course, leads to undefined behaviour. It is mandatory to assign `nullptr` to dangling pointers in order to avoid undefined behaviour.

Recalling what is the scope of a variable, we know that a variable can be accessed only in a specific region of the code (that is, the *scope* of the variable).

The first need for the pointers regards the possibility to access the heap memory region. This way, we can access manually a large area, allocating and de-allocating as we please. Furthermore, there are complex data structures like Linked Lists, Trees and graphs which rely on pointers to work properly. But the most important application regard the possibility of sharing data outside of the simple scope of the single application or function. 