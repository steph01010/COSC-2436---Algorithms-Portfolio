"""
Lab Exercise: Selection Sort
Course: Introduction to Algorithms
Reference: Grokking Algorithms, Chapter 2 -- Selection Sort

Complete the TODOs below to implement:
  1. find_smallest(arr)
  2. selection_sort(arr)
  3. rank_artists(plays)
"""


def find_smallest(arr):
  smallest_value = arr[0]
  smallest_index = 0

  for i in range(1, len(arr)):
    if arr[i] < smallest_value:
      smallest_value = arr[i]
      smallest_index = i 
  return smallest_index


def selection_sort(arr):
    newArr = []
    copiedArr = list(arr)

    for i in range(len(copiedArr)):
      smallest = find_smallest(copiedArr)
      newArr.append(copiedArr.pop(smallest))

    return newArr


def rank_artists(plays):

  remaining = list(plays.keys())
  ranked = []

  while len(remaining) > 0:
    largest_index = 0 

    for i in range(1, len(remaining)):
      if plays[remaining[i]] > plays[remaining[largest_index]]:
        largest_index = i

    ranked.append(remaining.pop(largest_index))
    
    # TODO: build a list of (artist, play_count) pairs, or a list of
    #       artist names that you can sort by looking up play counts

    # TODO: use selection-sort-style logic to order the artists by
    #       play count, from most played to least played

    # TODO: return the list of artist names in that order
  return ranked


if __name__ == "__main__":
    # ---- Part 1 tests: find_smallest ----
    print(find_smallest([5, 3, 6, 2, 10]))   # expected: 3
    print(find_smallest([1, 2, 3]))          # expected: 0
    print(find_smallest([7]))                # expected: 0

    # ---- Part 2 tests: selection_sort ----
    print(selection_sort([5, 3, 6, 2, 10]))  # expected: [2, 3, 5, 6, 10]
    print(selection_sort([]))                # expected: []
    print(selection_sort([4, 4, 1]))         # expected: [1, 4, 4]

    original = [9, 1, 5]
    selection_sort(original)
    print(original)                          # expected: [9, 1, 5] (unchanged!)

    # ---- Part 3 test: rank_artists ----
    plays = {
        "Radiohead": 156,
        "Kishore Kumar": 141,
        "The Black Keys": 35,
        "Neutral Milk Hotel": 94,
        "Beck": 88,
        "The Strokes": 61,
        "Wilco": 111,
    }
    print(rank_artists(plays))
    # expected: ['Radiohead', 'Kishore Kumar', 'Wilco', 'Neutral Milk Hotel',
    #            'Beck', 'The Strokes', 'The Black Keys']

# ---- Part 4: Analysis Questions ----
# 1. find_smallest takes O(n) time, and selection sort calls it n times.
#    What is the overall running time?
#
#           -The overall running time is O(n^2) because `find_smallest`, which takes O(n) time is multiplied by selection sort. Since `find_smallest` takes O(n) time and is called n times, the two are multiplied together, resulting in an overall running time of O(n^2). 
#
#
# 2. On each pass, the copy shrinks: you check n elements, then n - 1,
#    then n - 2, and so on. On average you check about 1/2 * n elements
#    per pass. Why is the running time still written as O(n^2) rather
#    than O(1/2 * n^2)?
#
#            -The overall running time is still written as O(n^2) because Big O notation ignores constant values like 1/2. The goal with Big O notation is the know how the running time grows as the input size grows. 
#
#
# 3. Chapter 2 says arrays are used more often than linked lists in practice. Based on what you built, why would that be?
#
#           - Arrays are used more often than linked list because it is easier and faster to access elements directly. In this selection sort, elements are constantly being accessed by their index while looking for the smallest value. With linked list, the program would have to go through each element one at a time to get to the one it needs, which can take longer, especially with list that have more elements. 
#
#
# ---- Challenge (Optional): in-place selection sort ----
# TODO: implement an in-place version of selection sort here if
#       attempting the challenge, and note one advantage of it in a
#       comment.
