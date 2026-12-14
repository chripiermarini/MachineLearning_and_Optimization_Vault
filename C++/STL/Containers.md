Containers are data structures that store collections of objects. there are different types of containers in the STL and serve different purposes:

1) Sequence containers, which store data in a linear sequence.
2) Associative containers, which store data in key-value pairs, allowing for fast lookup, insertion and deletion.
3) Unordered containers, which the same thing as associative containers, but do not maintain any specific order of elements.
4) Container adapters, which are not specifically containers, but they modify the behaviour of existing containers to provide a different interface. 

#### Sequence containers 

In the *sequence containers*, data is stored in a specific order, and each element can be accessed using the position in the sequence. The most common containers are *vectors*, *deques* and *lists*.

Vectors are the standard container object, they have dynamic size and they are widely used to provide random access to elements. Deques are double-ended queues, and they are fast insertion and deletion at beginning or at the end of the container. These are widely used whenever it is needed to have stacks or queues-like containers. Finally, we have lists, which allow for fast insertion or deletion at any point in the container, and random access is not important. 

#### Associative containers 

Associative containers store  data in key-value pairs. *Sets* also save the order in which the elements are inserted, in case the information is important. *Pairs* are also quite important (and we already used them) as they store pair of elements which can also be of different type. We can access both of them through the `.first` or `.second` member. Finally, we have the *maps*, which are easily the most used. Maps work exactly as dictionaries do in Python, saving data in key-value pair. They can be considered as if they were collection of pairs. They allow for easy insertion and deletion, as well as fast lookups if needed.

Important note for *unordered containers*, which are associative containers where the order of insertion is not important. 

### Container adapters

Container adapters modify the interface that connects with existing containers. The most common examples are [Queues and stacks](Queues%20and%20stacks.md).

###### Important functions
1) [Pop back](Pop%20back.md)
2) [Pop front](Pop%20front.md)
3) [Push back](Push%20back.md)
4) [Push front](Push%20front.md)