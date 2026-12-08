# Lab Report — Chapter 8: Balanced Trees

*Complete both sections and commit this file with your code.*

## Test Results

*Paste your output — both tree heights, comparison counts, and the AVL result.*

```
=== Part 1: Basic BST operations ===
[20, 30, 40, 50, 70]
3
True
3
=== Part 2: Same values, different insertion order ===
Tree A height: 4
Tree B height: 12
Tree A in-order: [10, 20, 25, 30, 35, 40, 45, 50, 60, 65, 70, 80]
Tree B in-order: [10, 20, 25, 30, 35, 40, 45, 50, 60, 65, 70, 80]
Tree A search comparisons for largest value: 3
Tree B search comparisons for largest value: 12
=== Part 3: AVL rotations fix the shape ===
AVL tree heigh after sorted insertion: 4
=== REFLECTION === 
See comments above for the reflection table. 

```

## Reflection Questions

1. **Explain a binary search tree to someone who has never programmed.**
   - Imagine playing a guessing game with someone where you have to guess the number they picked. Every time you guess they tell you if the number they are thinking of is higher or lower. A binary search tree works in a similar way. Each node represents a number, and the root is the starting point. If the number being searched for is smaller than the current node, you go left. If it is larger, you go right. You keep doing this until you find the number.

2. **A tree built from sorted input performs no better than a plain list. Explain why, using your own two trees.**
   -When comparing my two trees, Tree A was more balanced because the values were inserted in mixed order. With Tree A, the program was able to find the largest value using only 3 comparisons. On the other hand, Tree B was built using sorted values, which caused each new node to be added to the right. This made the tree look more like a linked list, requiring 12 comparisons to find the same value. This shows how inserting values in sorted order can make a binary search tree less efficient

3. **Chapter 8 says balanced trees are used for database indexes. Based on what you built, why is a tree a good fit for that job?**
   -Based on what I learned from building these trees, balanced trees are useful for databases because they make searching and inserting information more efficient. With a balanced tree, the program does not have to check every node to find the information it needs. Instead, it can eliminate parts of the tree as it searches. This is especially helpful when working with large amounts of information because it saves time when searching through data.
