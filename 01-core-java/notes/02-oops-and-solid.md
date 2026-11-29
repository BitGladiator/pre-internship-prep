
# Day 3 - OOPs and SOLID Principles (Part 1)

## 1. Objective

Today I studied the fundamental concepts of
Object-Oriented Programming and learned how to
write maintainable Java code using interfaces
and the Strategy Design Pattern.

## 2. Concepts Learned

### Encapsulation
Wrapping data and methods into a class and
restricting direct access using access modifiers.

### Abstraction
Hiding implementation details and exposing
essential functionality.

### Runtime Polymorphism
The method implementation is selected at runtime
based on the actual object.

### Interface vs Abstract Class
An interface defines a contract, whereas an
abstract class can provide shared state and behavior.

### Composition Over Inheritance
Composition represents a HAS-A relationship.
It promotes flexible and loosely coupled designs.

## 3. Strategy Design Pattern

The Strategy Pattern defines a family of algorithms
and makes them interchangeable.

### Practical Implementation

Created a discount calculator using:

- DiscountStrategy interface
- NoDiscount implementation
- PremiumDiscount implementation
- FestivalDiscount implementation
- DiscountCalculator class

### Problem Solved

Replaced conditional discount logic with
separate strategy implementations.

### Benefits

- Reduced conditional logic.
- Improved code maintainability.
- Added new discount types without modifying
  the existing calculator.
- Improved extensibility through interfaces.

## 4. Actual Terminal Output

Paste the output from your Java program here.

## 5. Bugs Hit & Fixed

Record any actual errors encountered,
their cause, and how you fixed them.

## 6. Key Learnings

Today I learned how interfaces, abstraction,
runtime polymorphism, and composition help
build clean and maintainable Java applications.

## 7. Files Created

Link to:
01-core-java/exercises/day-03-strategy-pattern/

## 8. Actual Terminal Output

<img src="images/Code-Output-02.jpg" width=600></img>