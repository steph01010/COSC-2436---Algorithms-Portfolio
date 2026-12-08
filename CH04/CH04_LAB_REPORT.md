# Lab Report — Chapter 4: Quicksort

*Complete both sections and commit this file with your code.*

## Test Results

*Paste your benchmark table — all six rows, including any `RecursionError`.*

```
Part 1: Divide & Conquer warm-ups
recursive_sum: 52
recursive_count: 12
recursive_max: 10
binary_search_recursive (target=8) : 9
binary_search_revursive (target=99) : -1

Part 2: Quicksort 
first pivot: [-3, 0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
random pivot: [-3, 0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
middle pivot: [-3, 0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

Part 3: Benchmark
Shape                   Strategy          Result
-------------------------------------------------------------
unsorted                first             0.001407 s
unsorted                random            0.001687 s
sorted                  first             RecursionError
sorted                  random            0.001481 s 
reverse sorted          first             RecursionError
reserse sorted          random            0.002916 s


```

## Reflection Questions

1. **Explain quicksort to someone who has never programmed.**
   - It is easy to understand how quicksort works when we compare it to organizing a pile of clothes by size, from smallest to largest. The very first thing you will do is pick a piece of clothing which will help serve as the refrence point. This piece of clothing represents the 'pivot', which will be used to compare the other pieces of clothing, which are the elements. Clothes that are smaller than the pivot will be placed in one pile, while clothes that are the same size or larger will be put in another pile. This process will be repeated will each smaller pile until all the clothes are organized by size. This is what quicksort does with elements in a list. 

2. **A random pivot usually avoids the worst case. Why does randomness help here?**
   - A random pivot helps aviod the worst case because it lowers the chances of repeatedly splitting list into uneven groups. If we were to choose the first element as the pivot, then there is a risk of quicksort diving the elements into one large group and one emtpy group, like when the list is already sorted. A random pivot increases the chances of creating balanced sub lists which improves the efficiency of quicksort. 

3. **Where does sorting show up in software you actually use?**
   - Sorting shows up in everyday applications like photo galleries. We can see this when pictures are organized by the date they were taken, from newest to oldest or vice versa. This is helpful to users because it makes finding specific photos easier, such as when looking for a picture from a particualr year, event, or even the most recently taken. 
