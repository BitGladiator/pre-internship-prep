# 01. JVM Architecture, Memory Model & String Internals

## 1. JVM Execution & Memory Mental Model

Java source code (`.java`) compiles into platform-independent bytecode (`.class`), which the JVM executes via three main subsystems:

1. **ClassLoader Subsystem:** Loads, links (verifies bytecode, allocates static variables), and initializes classes dynamically at runtime.
2. **Runtime Data Areas:**
   - **Heap (Shared):** Stores all object instances and arrays. Managed by the Garbage Collector (GC).
   - **JVM Stack (Per-Thread):** Stores stack frames for method calls, local primitive variables, and object *references* (pointers to Heap objects).
   - **Metaspace (Native Memory):** Stores class metadata, method bytecode, and static variable definitions (replaced PermGen in Java 8).
3. **Execution Engine:** Combines an interpreter with a **JIT (Just-In-Time) Compiler** that compiles frequently executed "hot" bytecode paths directly into native machine code.

<img src="images/JVM-Memory.jpg" width="800" />

---

## 2. String Immutability & The String Constant Pool

`String` in Java is **immutable** (`final class String` backed by a `private final byte[] value` since Java 9's Compact Strings optimization).

### Why Strings Are Immutable

* **String Pool Caching:** Multiple references pointing to the same literal (`"hello"`) safely share one Heap object without risking unintended side effects.
* **Hashcode Caching:** `String` caches its `hashCode()` after the first computation, making it an ideal `HashMap` key ($O(1)$ lookup without recomputing hashes).
* **Thread Safety & Security:** Immutable objects require no synchronization across threads and cannot be mutated after passing security/file-path checks.

### `String` vs. `StringBuilder` vs. `StringBuffer`

| Feature | `String` | `StringBuilder` | `StringBuffer` |
| --- | --- | --- | --- |
| **Mutability** | Immutable | Mutable | Mutable |
| **Thread Safety** | Yes (via immutability) | No | Yes (`synchronized` methods) |
| **Performance** | Slow for repeated concatenation ($O(n^2)$ copies) | Fastest for single-threaded manipulation | Slower than `StringBuilder` due to lock overhead |
| **When to Use** | Constants, map keys, fixed text | Loops, dynamic query/log building | Legacy multi-threaded shared buffers |

---

## 3. Core Gotchas & Edge Cases

* **`==` vs. `.equals()`:** `==` compares memory references (addresses on the Heap); `.equals()` compares character sequences. Using `==` on strings fails whenever one string is created via `new String(...)` or computed at runtime.
* **String Concatenation Inside Loops:** Writing `result += item` inside a loop allocates a new `StringBuilder` and `String` object on every iteration. Always instantiate a single `StringBuilder` outside the loop.
* **Integer Cache Trap (`-128` to `127`):** Wrapper classes like `Integer` cache values from `-128` to `127`. `Integer.valueOf(100) == Integer.valueOf(100)` is `true`, whereas `Integer.valueOf(200) == Integer.valueOf(200)` is `false`. Always use `.equals()` for wrapper comparisons.
* **`equals()` and `hashCode()` Contract:** If two objects are equal according to `.equals()`, they **must** return the same `hashCode()`. Overriding `equals()` without `hashCode()` breaks `HashMap` and `HashSet` lookups.

