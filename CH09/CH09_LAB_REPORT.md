# Lab Report — Chapter 9: Dijkstra's Algorithm

## Test Results

```
=== Part 1: Book's Start/A/B/Finish graph ===
{'start': 0, 'a': 5, 'b': 2, 'finish': 6}
{'start': None, 'a': 'b', 'b': 'start', 'finish': 'a'}
['start', 'b', 'a', 'finish']
=== Part 2: Twin Peaks -> Golden Gate Bridge ===
BFS path (fewest hops):
['twin_peaks', 'a', 'b', 'golden_gate']
Dijkstra path (lowest cost):
['twin_peaks', 'c', 'd', 'e', 'golden_gate']
Dijkstra total cost:
12
=== Part 3: Negative-weight edge breaks Dijkstra ===
{'start': 0, 'b': -8, 'a': 2, 'finish': 6}
{'start': None, 'b': 'a', 'a': 'start', 'finish': 'b'}
['start', 'a', 'b', 'finish']
```

## Reflection Questions

**1. Explain Dijkstra's algorithm to someone who has never programmed.**

Dijkstra's algorithm is a way to find the cheapest route from one place to another. For example, if you are planning a road trip, you might have multiple routes to reach your destination. Each road could have a different travel time. Instead of choosing the route with the fewest turns, the algorithm compares the total travel time and chooses the cheapest route.

**2. Why does the algorithm always pick the cheapest unprocessed node next, instead of going in order?**

The algorithm picks the cheapest unprocessed node because it wants to find the lowest total cost possible. If it just went in order, it could end up choosing a more expensive route before checking a cheaper one. By choosing the lowest cost first, it can avoid wasting time checking routes that are already more expensive.

**3. Where does the "cost" on an edge come from in real routing software, and how does changing what you measure change the answer without changing the algorithm?**

The cost of an edge can represent travel time, distance, tolls, or other things depending on what is being measured. Changing what we measure can change which path the algorithm chooses. For example, the fastest path might not be the shortest path because a longer road could have less traffic and take less time to drive.
