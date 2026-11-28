# JVM Memory and String Internals

## 1. Objective

Today I studied JVM memory management, String internals,
ClassLoader basics, Garbage Collection, and the
equals() and hashCode() contract.

## 2. Concepts Learned

### JVM, JRE and JDK
- JVM executes Java bytecode.
- JRE provides the runtime environment.
- JDK provides tools to develop Java applications.

### Stack vs Heap
- Stack stores method execution frames and local variables.
- Heap stores objects and arrays.
- Each thread has its own stack.
- Heap memory is shared among threads.

### ClassLoader
- Bootstrap ClassLoader
- Platform ClassLoader
- Application ClassLoader

### Garbage Collection
- GC reclaims memory occupied by unreachable objects.
- System.gc() is a request, not a guarantee.

### Primitive vs Wrapper
- int and Integer
- double and Double
- char and Character
- boolean and Boolean

### String Internals
- String is immutable.
- String literals can be reused through String Pool.
- == compares references.
- equals() compares contents.
- StringBuilder is mutable.

### equals() and hashCode()
- Equal objects must have equal hash codes.
- Equal hash codes do not guarantee equal objects.
- Both methods should be overridden together.

## 3. Practical Implementation

File: StringAndEqualityDemo.java

Implemented:
- String literal comparison.
- String object comparison.
- StringBuilder modification.
- HashSet lookup without hashCode().
- HashSet lookup with equals() and hashCode().

## 4. Actual Terminal Output

<img src="images/Code-Output-01.jpg" width=600></img>

## 5. Bugs Hit & Fixed

Issue:
HashSet lookup may fail when equals() is overridden
without a matching hashCode() implementation.

Fix:
Overrode hashCode() using the same employee ID
used by equals().

## 6. Key Learnings

Today I understood how Java handles memory,
how String objects are reused, and how hash-based
collections depend on equals() and hashCode().

## 7. Files Created

- StringAndEqualityDemo.java
- notes/01-jvm-and-strings.md
