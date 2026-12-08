# Lab Report — Chapter 6: Breadth-First Search

*Complete both sections and commit this file with your code.*

## Test Results

*Paste your output for all three searches — reachable, distance, and full path.*

```
True
True
2 
['you', 'claire', 'thom', 'diego']
True
['create_repo_template', 'write_starter_code', 'write_tests', 'create_classroom_assignment', 'invite_students', 'grade_submissions']

```

## Reflection Questions

1. **Explain breadth-first search to someone who has never programmed.**
   - Breadth-first search is basically looking for something in the closest range possible before moving a bit farther away. Think about it like searching for an outfit at the mall. First, you check the stores on the first floor, starting from the closest one to you and moving to the next one to find what you are looking for. If you can't find it on the first floor, you move to the second floor and continue your search. The queue keeps track of which stores you still need to check. This way, you seach one level at a time before moving on to the next. 

 2. **Two people in your network each know the other. Walk through what happens without the `searched` set.**
   -  If the searched set is missing while there is a path between two people, the program could get stuck in a loop, going back and forth between them. For example, if Genesis knows Gaby and Gaby knows Genesis, they would continously add each other to the queue. The program could potentially run forever because it would keep checking the same people over and over again. 

3. **Where does this show up in real software?**
   - Breadth-first search can be used on social media platforms to help find people you may know. The program can look at your friends first and then look at their friends to find other people you might know. It keeps track of who to check next and works through each group before moving farther through the network. This can help find people who are connected to you through mutual friends.
