# Lab Report — Chapter 7: Trees and Huffman Coding

*Complete both sections and commit this file with your code.*

## Test Results

*Paste your BFS and DFS orders, your encode/decode round trip, and your bit counts.*

```
Part 1: Directory traversal
BFS order:
root
docs
media
web
notes.txt
todo.txt
draft.docx
photo.png
song.mp3
index.html
style.css
DFS order:
root
docs
notes.txt
todo.txt
draft.docx
media
photo.png
song.mp3
web
index.html
style.css
Part 2: DFS vs BFS shortest path counterexample
DFS found target node:
<_main_.TreeNode object at 0x7f7860aebe00>
BFS found target node: 
<_main_.TreeNode object at 0x7f7860a24510>
Part 3: Mini Huffman Coding
Character frequencies:
{'h': 1, 'u': 3, 'f': 4, 'm': 2, 'a': 1, 'n': 3, ' ' : 5, 'c': 2, 'o': 2, 'd': 2, 'i': 3, 'g': 1, 'b': 1, 'l': 1, 's': 3, 't': 1, 'r': 3, 'e': 5, 'q': 1}
Code table: 
{'f': '000', 'c': '0010', 'l': '00110', 'b': '00111', ' ': '010', 'e': '011', 'u': '1000', 'r': '1001', 'n': '1010', 'i': '1011', 's': '1100', 'q': '11010', 'o': '11011', 'm': '11100', 'd': '11101', 'h': '111100', 'g': '111101', 'a': '111110', 't': '111111'}
Encoded bitstring: 
11110010000000001110011111010100100010110111110110111010111101010001111000101100110111011100010111111100101101111000100001001110111110001000010010111101010000111010001010110111100
decoded text:
huffman coding builds trees from frequencies
Round trip matches original:
True
Fixed-width bit count (8 times length of string):
352
Compressed bit count: 
179
```

## Reflection Questions

1. **Explain the difference between BFS and DFS to someone who has never programmed.**
   - BFS and DFS are two different ways of searching through information. With BFS, everything on the first level is checked before moving on to the next level. DFS differs from BFS because DFS follows one path as far as it can before going back and checking the other paths. For example, if we were to look for something like BFS in a house, we would look through every room on the first floor of the house before going up stairs. On the other hand, if we were to looking for something in a house like DFS, we would explore one room and continue through connected rooms as far as possible (like a room connected to a basement or the attic) before returning to explore the other rooms. 

2. **Why do frequent letters get shorter codes? Use your own code table.**
   - Frequent letters get shorter codes because they appear more often in the text. It is done this way to help reduce the total number of bits needed to encode the text. This is seen in my code table. The space character and the letter 'e' appear 5 times each and both have a 3 bit codes. Letters like 'h' or 't' appear only once each and have 6  bit codes. This shows how Huffman coding gives shorter codes to more frequent characters to help save space. 

3. **Your decoder reads a stream of bits with no separators and still gets it right. Why is there never any ambiguity?**
   - There is never ambiguity because Huffman coding uses prefix-free codes. In other words, no character's code is the beginning of another character's code. This allows the decoder to read the bits from left to rigth and know when it has found a complete code for a character. In my code table, the letter 'f' has the code '000' and no other character's code starts with '000'. This allows the decoder to correctly identify each character without needing separators between the codes. 
