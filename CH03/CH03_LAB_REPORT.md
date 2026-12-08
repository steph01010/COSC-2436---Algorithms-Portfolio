# Lab Report — Chapter 3: Recursion

*Complete both sections and commit this file with your code.*

## Test Results

*Paste your output, including part of the call-stack trace.*

```
-----Task 1: find_file -----
-> entering: /root
   -> entering: /root/readme.txt
   <- exiting: /root/readme.txt
   -> entering: /root/photo.jpg
   <- exiting: /root/photo.jpg
   -> entering /root/documents
      -> entering: /root/documents/resume.docx
      <- exiting: /root/documents/resume.docx
      -> entering: /root/documents/cover_letter.docx
      <- exiting: /root/documents/cover_letter.docx
      -> entering: /root/documents/taxes
         -> entering: /root/documents/taxes/2022.pdf
         <- exiting: /root/documents/taxes/2022.pdf
         -> entering: /root/documents/taxes/2023.pdf
         <- exiting: /root/docuements/taxes/2023.pdf
      <- exiting /root/documents/taxes
   <- exiting: /root/documents
<- exiting: /root
/root/documents/taxes/2023.pdf
-> entering: /root
   -> entering: /root/readme.txt
   <- exiting: /root/readme.txt
   -> entering: /root/photo.jpg
   <- exiting: /root/photo.jpg
   -> entering: /root/documents
      -> entering: /root/documents/resume.docx
      <- exiting: /root/documents/resume.docx
      -> entering: /root/documents/cover_letter.docx
      <- exiting: /root/documents/cover_letter.docx
      -> entering: /root/documents/taxes
         -> entering: /root/docuemts/taxes/2022.pdf
         <- exiting: /root/documents/taxes/2022.pdf
         -> entering: /root/documents/taxes/2023.pdf
         <- exiting: /root/documents/taxes/2023.pdf
      <- exiting: /root/documents/taxes
   <- exiting: /root/documents
   -> entering: /root/music
      -> enterting: /root/music/song1.mp3
      <- exiting: /root/music/song1.mp3
      -> entering: /root/music/song2.mp3
      <- exiting: /root/music/song2.mp3
      -> entering: /root/music/playlists
         -> entering: /root/music/playlist/workout.m3u
         <- exiting: /root/music/playlist/workout.m3u
      <- exiting: /root/music/playlist
   <- exiting: /root/music
   -> entering: /root/empty_folder
   <- exiting: /root/empty_folder
<- exiting: /root
None
----- Task 2: count_files -----
9
----- Task 3: total_size -----
374
----- Task 4 (bonus): print_tree_with_depth -----
root
 readme.txt
 photo.jpg
 documents
   resume.docx
   cover_letter.docx
   taxes
   2022.pdf
   2023.pdf
 music
   song1.mp3
   song2mp3
   playlists
   workout.m3u
empty_folder
   
```

## Reflection Questions

1. **Explain recursion to someone who has never programmed.**
   - To understand recursion is it helpful to compare it to Russian nesting dolls. When the Russian nesting doll is open, there is another smaller doll inside and then another and another. This process continues until reaching the smallest doll. In recursion, a function works in a similar way because it calls itself repeatedly until the condition is met. In a properly written recursion, the smalleset doll represents the base case because it is the point where there are no more dolls to open, thus ending the recusion. 

2. **An empty folder is a legitimate base case, not an error. Why does treating it as an error break the program?**
   - An empty folder signals that the recursion has reached the end of that path and, therefore, there is nothing else left to search through, so the function should return normally. Treating an empty folder as an error could stop the recursion prematurely, despite there being no actual error. 

3. **A folder nested 10,000 levels deep would crash your code. Why?**  
   - A folder nested 10,000 levels deep would cause the function to call itself thousands of times. This would be an issue because each call takes up space on the call stack. Eventually, the program would reach its recursion limit and stop, preventing the call stack from continuing to grow and potentially causeing a stack overflow. 
