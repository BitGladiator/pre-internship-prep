# Maps and Sets

## Topics
- Map and Set basics
- HashMap internals: buckets, hashing, collisions, `equals()` and `hashCode()`
- Load factor, resizing, and Java 8+ treeification
- LinkedHashMap: insertion order and access order
- TreeMap: sorted keys and Red-Black Tree
- Comparable and Comparator
- LRU Cache using LinkedHashMap
- Multi-field Comparator chains

## Map and Set
A `Map<K, V>` stores key-value pairs. Keys are unique; inserting an existing key replaces its value.

A `Set<E>` stores unique elements. `HashSet` is implemented using a `HashMap` internally.

## HashMap
HashMap uses a hash table. It calculates a hash from a key and uses it to choose a bucket.

Different keys can map to the same bucket; this is a hash collision. Java handles collisions within the bucket. In Java 8+, a sufficiently crowded bucket may be converted from a linked list to a balanced tree, subject to implementation thresholds and table capacity.

Important contract:
- If `a.equals(b)` is true, `a.hashCode()` and `b.hashCode()` must be equal.
- Equal hash codes do not guarantee that two objects are equal.



Typical expected operation costs:
- `put()`, `get()`, `remove()`: O(1)
- A collision-heavy list bucket can require O(n); a tree bucket can require O(log n).

## LinkedHashMap
LinkedHashMap combines hash-table lookup with links that preserve iteration order.
- Default constructor behavior: insertion order.
- Access-order mode: recently accessed entries move to the end.
- Access-order mode is useful for an LRU cache.

## TreeMap
TreeMap keeps keys sorted using their natural ordering or a Comparator. It is based on a Red-Black Tree.
- `put()`, `get()`, `remove()`: O(log n)
- Useful methods: `firstKey()`, `lastKey()`, `lowerKey()`, `higherKey()`, `headMap()`, `tailMap()`.

## Comparable vs Comparator
- `Comparable<T>` is implemented by the class and defines natural ordering with `compareTo()`.
- `Comparator<T>` defines an external/custom ordering with `compare()`.
- Comparator chains can combine rules with `thenComparing()`.


## Complexity notes
| Structure / operation | Typical complexity |
|---|---:|
| HashMap get/put/remove | O(1) expected |
| LinkedHashMap get/put/remove | O(1) expected |
| TreeMap get/put/remove | O(log n) |
| LRU cache get/put | O(1) expected |
| List sorting | O(n log n) |


## Terminal Output
<img src="images/Code-Output-06.jpg" width="600"></img>
<img src="images/Code-Output-07.jpg" width="600"></img>


