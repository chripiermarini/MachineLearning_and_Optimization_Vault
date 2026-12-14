The `size_t` data type is a specific unsigned `int`-like data type that is tailormade for defining the sizes of arrays within a code. 

One could think that the appropriate data type to use for this task would be `int`, but `int` is a fixed data type which allocates 4 bytes (32 bits) in memory. hence, the actual size can count up to about 2.4 billion if signed. Since on modern 64-bit system memory can span terabytes, this is not advisable. 

`size_t` fixes this problem by being an unsigned (always positive) value to math automatically the architecture's memory pointer (`void*`) size, which is actually 32 for 32-bit systems and 64 for 64-bit systems. 

This way, when we have 32-bti systems, memory size is 4 bytes, for 64-bit systems it is 8 bytes. 