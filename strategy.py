# from abc import ABC, abstractmethod

# # Strategy interface
# class ShippingStrategy(ABC):
#     @abstractmethod
#     def calculate_cost(self, weight):
#         pass

# # Concrete Strategies
# class AirShipping(ShippingStrategy):
#     def calculate_cost(self, weight):
#         return weight * 10

# class GroundShipping(ShippingStrategy):
#     def calculate_cost(self, weight):
#         return weight * 5

# class SeaShipping(ShippingStrategy):
#     def calculate_cost(self, weight):
#         return weight * 2

# Context
# class ShippingCostCalculator:
#     def __init__(self, strategy: ShippingStrategy):
#         self.strategy = strategy

#     def set_strategy(self, strategy: ShippingStrategy):
#         self.strategy = strategy

#     def calculate(self, weight):
#         return self.strategy.calculate_cost(weight)

# # Example usage
# calculator = ShippingCostCalculator(AirShipping())
# print(calculator.calculate(10))  # Output: 100

# calculator.set_strategy(SeaShipping())
# print(calculator.calculate(10))  # Output: 20



#   (Strategy)
# class Operation:
#     def execute(self, a, b):
#         pass

#  (Concrete Strategies)
# class Addition(Operation):
#     def execute(self, a, b):
#         return a + b

# class Subtraction(Operation):
#     def execute(self, a, b):
#         return a - b

# class Multiplication(Operation):
#     def execute(self, a, b):
#         return a * b

#  Context
# class Calculator:
#     def __init__(self, strategy: Operation):
#         self.strategy = strategy

#     def set_strategy(self, strategy: Operation):
#         self.strategy = strategy

#     def calculate(self, a, b):
#         return self.strategy.execute(a, b)

#
# calc = Calculator(Addition())
# print(calc.calculate(5, 3))

# calc.set_strategy(Subtraction())
# print(calc.calculate(5, 3))

# calc.set_strategy(Multiplication())
# print(calc.calculate(5, 3))



#   (Strategy)
# class PaymentStrategy:
#     def pay(self, amount):
#         pass

#  (Concrete Strategies)
# class CreditCardPayment(PaymentStrategy):
#     def __init__(self, card_number, cardholder_name):
#         self.card_number = card_number
#         self.cardholder_name = cardholder_name

#     def pay(self, amount):
#         return f"Paid {amount} using Credit Card: {self.card_number} (Cardholder: {self.cardholder_name})"

# class PayPalPayment(PaymentStrategy):
#     def __init__(self, email):
#         self.email = email

#     def pay(self, amount):
#         return f"Paid {amount} using PayPal (Email: {self.email})"

# class CashPayment(PaymentStrategy):
#     def pay(self, amount):
#         return f"Paid {amount} using Cash"

# # کلاس Context
# class PaymentProcessor:
#     def __init__(self, strategy: PaymentStrategy):
#         self.strategy = strategy

#     def set_strategy(self, strategy: PaymentStrategy):
#         self.strategy = strategy

#     def process_payment(self, amount):
#         return self.strategy.pay(amount)

#
#
# credit_card = CreditCardPayment("1234-5678-9012-3456", "John Doe")
# payment_processor = PaymentProcessor(credit_card)
# print(payment_processor.process_payment(100))  
#  Paid 100 using Credit Card: 1234-5678-9012-3456 (Cardholder: John Doe)

# paypal = PayPalPayment("johndoe@example.com")
# payment_processor.set_strategy(paypal)
# print(payment_processor.process_payment(200))  
#  Paid 200 using PayPal (Email: johndoe@example.com)

# cash = CashPayment()
# payment_processor.set_strategy(cash)
# print(payment_processor.process_payment(50))  
