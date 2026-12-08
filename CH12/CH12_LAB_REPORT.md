# Lab Report — Chapter 12: K-Nearest Neighbors

*Complete both sections and commit this file with your code.*

## Test Results

*Paste your output — the k comparison, the before/after normalization results, and your recommendation.*

```
[{'features': [6, 4], 'label': 'orange'}, {'features': [7, 3], 'label': 'orange'}, {'features': [6, 3], 'label': 'orange'}]
orange
dog 
cat 
dog 
standard
premium
likes 
4.666666666666667
4.666666666666667

```

## Reflection Questions

1. **Explain k-nearest neighbors to someone who has never programmed.**
   - K-nearest neighbors looks at the people or things that are the most similar and uses them to make a prediction. For example, if most of the people around you like the same things as you do, like playing horror games and reading mystery books, then you probably have the same interests. 

2. **Two classmates pick k = 1 and k = 15 on the same data and get different answers. What is each one doing wrong, or right?**
   - When k = 1, it only looks at the closest neighbor, which can cause it to give the wrong answer if that neighbor is mislabeled. When k = 15, it looks at every point in the dataset, even the ones that are farthest away. This can also give the wrong answer because those points might not be as similar. Choosing a number in between can help give a better prediction by looking at the closest neighbors without including too many unrelated points, like k = 5. 

3. **Chapter 12 says Netflix-style recommendations work this way. Describe how someone's viewing history becomes the "features."**
   - Someone's watch history can be turned into numbers based on the movies or shows they have watched and how they rated them. These numbers become the features that are used to compare their interest with other people. Netflix can then find people with similar viewing habits and recommend movies pr shows they might enjoy. 
