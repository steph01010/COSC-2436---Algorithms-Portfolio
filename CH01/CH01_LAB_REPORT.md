# Lab Report — Chapter 1: Binary Search

*Complete both sections and commit this file with your code.*

## Test Results

*Paste your printed step counts and describe what your growth chart shows.*
```text
9
10 
9 
2 
128 
7 
8 
256 
8 
9 
1024 
10 
11 
2048 
11 
12 
10 10 3 
100 100 6 
1000 1000 9 
10000 10000 13 
100000 100000 16 
1000000 1000000 19 
10 
11
```

The results show the difference between how linear and binary search grow. Linear search has a one-to-one growth, as shown when the rate of steps grew at the same rate as the the size of the list. Binary search does not have the same result as linear search. In fact, it increases more slowly. For example, it only took 9 steps for 1,000 items while in linear search it takes 1,000 steps for 1,000 items. This growth chart showcases how linear search is O(n) and binary search is O(log n). 

## Reflection Questions

1. **Explain binary search to someone who has never programmed.**
   - Binary search works similar to that of a person looking up a word in a dictionary. Usually, people do not start on the first page and make their way through until they have found the word they are looking for, intstead the dictionary is opened somewhere near the middle. From that point, it is easy to tell whether the word they are looking for is on the first part of the book or the latter half. If the word is in the first part, then then latter part of the book can be ignored, saving a lot of time and vice versa. The process is repeated, cutting the remaing sections in half, until the word is found. This is essentially how binary search works. A sorted list that gets cut in half repeatedly until the target value is found. Binary search is significantly faster than linear search when working with larger data sets because it eliminiates half of elements with each step. This reduces the time spent looking through unnecessary elemetents. 

2. **Doubling the list adds only one step to binary search. Why does that happen?**
   - This happens because binary search removes half of the remaining list after every guess. It doesn't matter if the list doubles in size because binary search only needs to add one additional step to cut the doubled list in half, eliminating the need to check twice as many items. This brings the amount left to search back down to the original size. This is showcased in the results when testing 1,024 and 2,048. Searching 1,024 items it only took 10 steps, while searching 2,048 items only took 11 steps. The number of items doubled in size but the search only took one more step. 

3. **Where does binary search show up in real software?**
   - Binary search can be used in software whenever data is sorted and a program needs to find something quickly and efficiently, like records. Binary search is especially useful when there is a large amount of sorted data because it can significantly cut down the search time needed to find the target value. 
