# 01. How Java Runs Code & How Strings Work

## 1. Where Things Live in Memory
When you run a Java file, it compiles to `.class` bytecode and runs inside the JVM. While it runs, Java splits memory into two main places:

* **Stack (per thread):** Keeps track of method calls, local primitive variables (`int`, `boolean`), and references (pointers) to objects. Gets cleared as soon as a method finishes.
* **Heap (shared across the app):** Where all actual objects (`new Object()`, arrays, Strings) live. Java's Garbage Collector cleans up unused objects here automatically.

<img src="images/JVM-Memory.jpg" width="600" />

---

## 2. Why Strings Are Immutable (Can't Be Changed)

Once you create a `String` in Java, you can't modify it. If you do `s = s + " world"`, Java actually creates a brand-new `String` object and leaves the old one behind.

Why Java does this:

1. **Saves memory (String Pool):** If two variables hold `"hello"`, Java points both to the exact same object in the String Pool instead of creating duplicates. That only works safely because neither variable can change the string.
2. **Safe for `HashMap` keys:** Since a String never changes, Java calculates its `hashCode()` once and caches it.
3. **Thread-safe by default:** Multiple threads can read the same String without locking.

### When to use which:

| Class | Editable | Thread-safe? | When to use |
| --- | --- | --- | --- |
| **`String`** | No | Yes | Normal text, constants, `HashMap` keys |
| **`StringBuilder`** | Yes | No | Building strings inside loops (way faster) |
| **`StringBuffer`** | Yes | Yes | Same as `StringBuilder`, only if shared across threads |

---

## 3. Mistakes That Trip People Up

* **Using `==` instead of `.equals()`:** `==` checks if two variables point to the exact same memory address, not if the text matches. Always use `.equals()`.
* **Concatenating with `+` inside a loop:** Doing `str += x` in a loop creates a new String object every single iteration. Use `StringBuilder` instead.
* **Integer caching (`-128` to `127`):** Java caches small `Integer` objects, so `Integer.valueOf(100) == Integer.valueOf(100)` returns `true`, while `200 == 200` returns `false`. Always use `.equals()` for `Integer`, `Long`, etc.
* **Forgetting `hashCode()` when overriding `equals()`:** If two objects are `.equals()`, they must have the same `hashCode()`, otherwise `HashMap` and `HashSet` won't find them.

## 4. What I Tested (`exercises/StringMemoryDemo.java`)

I wrote a small script to check reference vs. value equality and see how much slower `+` actually is compared to `StringBuilder` over 50,000 iterations.

Output from running it locally:

<img src="images/Code-Output-01.jpg" width="600" />

---

## 5. Quick Takeaway

Use `.equals()` instead of `==` for Strings and wrapper classes, switch to `StringBuilder` whenever building strings in a loop, and never override `equals()` without overriding `hashCode()`.

