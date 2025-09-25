# Challenge 6 - Integer Sorting

Given a list of 1 million random numbers, find the number that appears the most.

Numbers are integers with values from 0 to 999.

To help you build/test the code, here are two sample files, one with 100 integers, and one with 10,000 integers.

Once your code is complete, please benchmark its performance on this list of 1 million integers. Please reserve this final list for your performance measurement.

Winners are selected by the community’s votes. Voters should select the responses which have the best performance or other notable attributes.

### Solution Explaination

Using Python the built-in collections.Counter() has a method that does exaclty this. It uses the underlying `dict` type to hash its values into a dictionary for quick referencing and counting. On average to return the top result for 10,000 items it was around 0.0017-0.002 seconds. For the 1Million list, it was around 0.12 seconds.

Originaly I had the script running .strip() on each line but it was causing the function call to be replicated that many times for each line on import and seemed to add uneccesary overhead if we can assume the source file is valid up front.
