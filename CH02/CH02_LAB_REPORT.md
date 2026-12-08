# Lab Report — Chapter 2: Selection Sort

*Complete both sections and commit this file with your code.*

## Test Results



```
3
0
0
[2, 3, 5, 6, 10]
[]
[1, 4, 4]
[9, 1, 5]
['Radiohead', 'Kishore Kumar', 'Wilco', 'Neutral Milk Hotel', 'Beck', 'The Strokes', 'The Black keys']

```

## Reflection Questions

1. **Explain selection sort to someone who has never programmed.**
   - Selection sort is like lining up people up by height. You scan the whole group, find the shortest person, and move then up to the front. Then you scan the remaining people, find the next shortest person and place them behind the first. You repeat this method until everyone is lined up in the correct order. Selection sort also has two ways of doing this. One of them is to copy the elements in the list and make a new ordered list and the other is to rearrange the list that it is looking at. 

2. **Your list gets twice as long. Does selection sort do twice the work, or more?**
   - Selection sort has to do more than twice the work when my list gets twice as long because there are now twice as many passes and each pass has more values to look through. For example, right now I have a list that looks like this: `[5, 3, 6, 2, 10]`. If I doubled my list, the 5 passes that selection sort does on my orginal list would turn into 10 passes because it would have more values to check during each pass.  

3. **Chapter 2 says arrays are used more often than linked lists in practice. Based on what you built, why would that be?*
   - Arrays are more often used because it is easier to access values using their index. This makes the process faster too while with linked list it would be slower because it needs to go through each element first. For example, in my `find_smallest` function, I could use `arr[i]` to directly access and compare each value in the list. All in all, arrays make it simple and convenient to work with when searching and sorting data. 
