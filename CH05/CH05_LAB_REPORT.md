# Lab Report — Chapter 5: Hash Tables

*Complete both sections and commit this file with your code.*

## Test Results

*Paste your cache hit/miss output and your collision comparison.*

```
555-1234
Not found
Allowed to Vote
Already voted!
Allowed to voted
MISS:
Contents of http://site.test/home
MISS:
Contents of http://site.test/about
HIT:
Contents of http://site.test/home
MISS:
Content of http://site.test/contact
HIT:
Contents of http://site.test/home
10
20 
None
0.6
6
3
8
4
```

## Reflection Questions

1. **Explain a hash table to someone who has never programmed.**
   - To understand the main idea of hash tables, it helps to compare them with vending machines. In a vending machine, each snack has a code like "A1" or "E3" that helps the machine detemine where the selected snack is located. If the codes "A1", "E3", ect... were not there the machine would have to search through every snack to locate the right one. A hash table works on a similar level by usinf a key to store and find the value. The hash function, which makes up a hash table along with an array, acts like the system inside the vending machine that takes the code and determines wcihch slot to access. This makes it possible for stored information to be found quickly without having to search through every item. 
2. **Chapter 5 says lookups are fast "on average." When is that not true, and what makes it go wrong?**
   - The reason that hash table lookups can change from "average case" time to "worst case" time is because of collisions. A collision happens when multiple keys are placed into the same slot. This issue can be resolved by using a linked list. That, however, can also become a problem if the linked list becomes too long because the program now has to search through more items to find the correct key, similar to an array. This happens when the hash function is not spread evenly across the available slots, causing lookups to become slower. 

3. **Your page cache avoided repeating expensive work. Where have you seen caching in software you use?**
   - One of the most common places where caching can be seen is in web browsers. The first time that a website is visited, the browser has to download resources like files and images, along with other content the website might have. Some of these resources can then be temporarily stored in the brower's cache. Then, the next time the website is visited again, the browser can reuse the stored resources instead of downloading everything again. This helps the website load faster and avoids repeating unnecessary work. 
