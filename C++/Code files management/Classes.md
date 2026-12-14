In C++, classes may contain either data or functions. In Python, those are referred to as attributes and methods.  

Furthermore, in C++ we may have also multiple *access specifiers*. Access specifiers are just ways in which data are stored, and they define which data can be accessed to, and which cannot. In Python, we do not have such possibility, as all methods can be accessed basically anytime, even though we have the convention of using an underscore to identify methods which should be private.

In C++, the access specifiers are the following: 

1) Public members, which can be accessed by any part of the code;
2) Private members, which can be accessed only within the class
3) Protected member, which can be accessed inside the code and by the classes that inherit the current one.