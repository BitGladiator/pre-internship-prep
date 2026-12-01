# Java Collections Internals

## 1. ArrayList vs LinkedList

### ArrayList
- Uses a dynamic array internally.
- Fast access using an index: O(1).
- Adding at the end: O(1) amortized.
- Inserting or removing in the middle: O(n).

### LinkedList
- Uses doubly linked nodes.
- Access by index: O(n).
- Adding or removing at either end: O(1).

### Key learning
ArrayList is generally preferable when frequent index-based access is required.

## 2. ArrayDeque

- Implements a double-ended queue.
- Supports insertion and removal at both ends.
- Can be used as a stack or queue.
- Useful methods: push(), pop(), peek(), addLast(), pollFirst().

## 3. PriorityQueue

- Uses a binary heap internally.
- Default behavior is a min-heap.
- offer(): O(log n)
- poll(): O(log n)
- peek(): O(1)

## 4. Fail-fast Iterators

- Detect certain structural modifications made outside the iterator during iteration.
- May throw ConcurrentModificationException.
- Iterator.remove() can safely remove the current element during iteration.

## 5. Coding Exercises

### Balanced Brackets
File: `BalancedBrackets.java`

Approach:
- Use ArrayDeque as a stack.
- Push opening brackets.
- Match each closing bracket with the top opening bracket.
- Check that the stack is empty at the end.

Time Complexity: O(n)

Space Complexity: O(n)

### Top-K Frequent Elements
File: `TopKFrequentElements.java`

Approach:
- Count frequencies using HashMap.
- Use PriorityQueue to identify the K most frequent elements.

Time Complexity: To be recorded after implementing the chosen approach.

Space Complexity: To be recorded after implementing the chosen approach.

## 7. Terminal Output
<img src="images/Code-Output-04.jpg"></img>
<img src="images/Code-Output-05.jpg"></img>


