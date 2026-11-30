
# OOPs and SOLID Principles (Part 1)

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


# Modern Java Modeling and SOLID (Part 2)

## 1. Objective

Today I studied advanced SOLID principles and modern
Java language features for creating maintainable
and structured applications.

## 2. Dependency Inversion Principle (DIP)

High-level modules should depend on abstractions
rather than concrete implementations.

Practical:
- Created PaymentGateway interface.
- Implemented RazorpayPayment and PaypalPayment.
- Injected PaymentGateway through the constructor
  of PaymentService.

Key learning:
Constructor injection reduces tight coupling.

## 3. Interface Segregation Principle (ISP)

Clients should not be forced to depend on methods
they do not use.

Practical:
- Created Workable interface.
- Created Eatable interface.
- Created Sleepable interface.
- Human implements all three.
- Robot implements only Workable.

Key learning:
Smaller interfaces improve modularity.

## 4. Immutable Record Classes

Records provide a concise way to model data.

Features:
- Automatically generated constructor.
- Accessor methods.
- equals(), hashCode() and toString().
- Record components are final.

Key learning:
Records are useful for data-carrying objects.

## 5. Enum with Behavior

Enums represent a fixed set of constants.

Practical:
Created PaymentMethod enum with:
- UPI
- CREDIT_CARD
- DEBIT_CARD

Added calculateFee() behavior to calculate
transaction fees.

## 6. Sealed Interfaces

A sealed interface restricts which classes
can implement it directly.

Practical:
Created PaymentState sealed interface.

Permitted implementations:
- PaymentInitiated
- PaymentSuccess
- PaymentFailed

## 7. Pattern Matching

Used switch pattern matching to process
different payment states.

Implemented exhaustive pattern matching
to handle every permitted payment state.

## 8. Practical Implementation

File: PaymentStateDemo.java

Implemented:
- Sealed PaymentState interface.
- Three payment record types.
- PaymentMethod enum.
- Transaction fee calculation.
- Exhaustive switch pattern matching.

## 9. Actual Terminal Output
<img src="images/Code-Output-03.jpg" width=600></img>


## 10. Bugs Hit & Fixed

Record actual errors encountered and
their solutions.

## 11. Key Learnings

Today I learned how Dependency Inversion,
Interface Segregation, records, enums,
sealed interfaces and pattern matching
help build maintainable Java applications.
