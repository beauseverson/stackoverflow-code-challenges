# 9 - Random Number Generator

Today's challenge is about random numbers. Programming languages usually contain functions to generate random numbers, but in this challenge, we will create our own. And then, we'll measure how random the output really is.

A good approach to generating pseudo-random numbers is a described in this [Stack Overflow answer](https://stackoverflow.com/a/11946674/29661192). It uses a linear congruential generator (LCG) algorithm.

### The Challenge

Create a Random Number Generator (RNG) using the LCG algorithm (or another of your choice).

For these algorithms, we need some starting inputs to create randomness. You can use your creativity to find the inputs which are somewhat non-deterministic. Some options could be:

* user input based, like the time between keystrokes, mouse movement or similar
* time based, like the time required to do something like ping a server, write a file, etc.
* other ideas, per your creativity

Using this RNG, generate 100,000 random integers with values between 0-100.

Then test the distribution for randomness in two ways:

* Shannon Entropy test: This test measures the distribution of the results, i.e., are values uniformly distributed among the possible set of values. An example of how to implement this test is in [this Stack Overflow answer](https://stackoverflow.com/a/42683943/29661192). (Follow the discrete distribution approach.) For random numbers from 0-100, the lowest entropy would be 0 and the highest entropy would be around 6.6 bits.
* Data compressibility test: Testing for uniform distribution is not a sufficient criteria for randomness. If the RNG produced an output of [0, 1, 2, 3 ...100, 0, 1, 2...] it would have a uniform distribution, but it wouldn't be very random. One way to check for this is by looking at how well the data compresses. Truly random data has no predictable patterns, so it is hard to compress. Data with sequential or repeating patterns compresses much more, revealing that the sequence isn’t truly random. To do this test, compress the data using a DEFLATE algorithm available in most programming languages, and compute the ratio of the size of the compressed and uncompressed data. Ideally we get a ratio close to 1.0, meaning that the data could not be compressed.

### Solution Explaination
