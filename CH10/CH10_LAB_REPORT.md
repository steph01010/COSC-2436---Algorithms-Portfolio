# Lab Report — Chapter 10: Greedy Algorithms

*Complete both sections and commit this file with your code.*

## Test Results

*Paste your scheduling result, both knapsack answers side by side, your set cover, and your subset counts.*

``` 
Part 1: Scheduled classes
[('Art', 9.0, 10.0), ('Math', 10.0, 11.0), ('Music', 11.0, 12.0)]
Part 2: Greedy knapsack choice
[('stereo', 3000, 4)]
Part 2: Greedy knapsack value 
3000
Part 2: Brute-force knapsack choice
[('laptop', 2000, 3), ('guitar', 1500, 1)]
Part 2 : Brute-force knapsack value
3500
Part 2: Gap between brute force and greedy
500
Part 3: Exact solver combinations to check for 5 stations
32
Part 3: Exact solver combinations to check for 20 stations
1048576
part 3: Exact solver combinations to check for 100 stations
1267650600228229401496703205376
Reflection
   The Huffman tree construction, that  I have used in an earlier lab, is an example of a greedy algorithm. It always combines the two lowest-frequency nodes first. The Huffman algorithm guarentess to find an optimal solution, unlike other greedy algorithms. 
```
## Reflection Questions

1. **Explain the greedy strategy to someone who has never programmed.**
   - A greedy strategy is when you make the best choice you can at each step without worrying too much about what comes next. For example, when packing up for a hiking trail, you might start by choosing the items that you deem the most essential first, not thinking about how much that given item is taking up in your backpack. You continue doing this until you run out of space. 

2. **Greedy was perfect for scheduling and wrong for the knapsack. What changed about the problem?**
   - With scheduling, the greedy algorithm was prefect because choosing the class that ended the earliest helped leave room for other classes. Other the other hand, the knapsack problem did not work prefectly with the greedy algorithm because the value and the weight of each item has to be considered together. The most valueable item did not always give the highest total value because it would take up more space, preventing other combinations of items from fitting and producing a higher total value. 

3. **You already wrote a greedy algorithm in an earlier lab — building the Huffman tree in Chapter 7 repeatedly merges the two lowest-frequency nodes. Is that one exactly optimal, or an approximation?**
   - Because the Huffman tree always combines the two lowest frequency nodes first, it guarentees an optimal solution. 
