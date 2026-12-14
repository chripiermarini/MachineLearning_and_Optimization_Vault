The source code is compiled using the compiler toolchain.

![Pasted image 20261029145134](../../Pictures/Pasted%20image%2020261029145134.png)

1) Case #1: in the compiler, we provide the C++ Source file. The compiler compiles an *assembly code file*. Then the assembler takes the assembly file and then we have the object file. 
2) Case #2: write an assembly file - maybe for a periferic.
3) Case #3: directly the *object file*.

The object files are ditched an unified together by a *linker*, to produce an *executable binary file*.

Usually, all the information is specified in a text file (e.g. a *Makefile*). 

#### Implementation and header files

Same argument, but the first have *.cpp* while the second one have the *.hpp*. Header files contain class definitions and function declaration, while implementation files contain executable code and must include their header files - the compiler needs to see the class definition and function implementation.
The code should always have only the header files.