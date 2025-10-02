Strategy Pattern Examples in Python
This repository contains Python implementations of the Strategy Design Pattern applied to three different use cases: Shipping Cost Calculator, Basic Calculator, and Payment Processor. The Strategy Pattern allows you to define a family of algorithms, encapsulate each one, and make them interchangeable.
Table of Contents

Overview
Examples
Shipping Cost Calculator
Basic Calculator
Payment Processor


Installation
Usage
Contributing
License

Overview
The Strategy Pattern is a behavioral design pattern that enables selecting an algorithm at runtime. This repository demonstrates the pattern with three practical examples:

Shipping Cost Calculator: Calculates shipping costs based on different shipping methods (Air, Ground, Sea).
Basic Calculator: Performs arithmetic operations (Addition, Subtraction, Multiplication) based on the selected strategy.
Payment Processor: Processes payments using different methods (Credit Card, PayPal, Cash).

Each example follows the same structure:

A strategy interface (or abstract base class) defining the algorithm.
Concrete strategy classes implementing the algorithm.
A context class that uses the strategy to perform the task.

Examples
Shipping Cost Calculator
This example calculates the cost of shipping based on the weight of a package and the chosen shipping method.

Strategy Interface: ShippingStrategy
Concrete Strategies: AirShipping, GroundShipping, SeaShipping
Context: ShippingCostCalculator

Example Usage:
calculator = ShippingCostCalculator(AirShipping())
print(calculator.calculate(10))  # Output: 100
calculator.set_strategy(SeaShipping())
print(calculator.calculate(10))  # Output: 20

Basic Calculator
This example performs basic arithmetic operations based on the chosen operation strategy.

Strategy Interface: Operation
Concrete Strategies: Addition, Subtraction, Multiplication
Context: Calculator

Example Usage:
calc = Calculator(Addition())
print(calc.calculate(5, 3))  # Output: 8
calc.set_strategy(Subtraction())
print(calc.calculate(5, 3))  # Output: 2

Payment Processor
This example processes payments using different payment methods.

Strategy Interface: PaymentStrategy
Concrete Strategies: CreditCardPayment, PayPalPayment, CashPayment
Context: PaymentProcessor

Example Usage:
credit_card = CreditCardPayment("1234-5678-9012-3456", "John Doe")
payment_processor = PaymentProcessor(credit_card)
print(payment_processor.process_payment(100))  # Output: Paid 100 using Credit Card: 1234-5678-9012-3456 (Cardholder: John Doe)

