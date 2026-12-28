
class car:
    def __init__(self,brand,model,fuel_type,price):
        self.brand=brand
        self.model=model
        self.fuel_type=fuel_type
        self.price=price

    def info(self):
        print(f"{self.brand},{self.model},{self.fuel_type},{self.price}")

    def Discounted_amount(self, discount_percent):
        discount = self.price * discount_percent / 100
        final_price = self.price - discount

        print(f"Original Price: {self.price}")
        print(f"Discount: {discount_percent}%")
        print(f"Final Price: {final_price}")


a=car("toyota","fortuner","petrol",2900000)
b=car("tata","sierra","diesel",4500000)

a.info()
b.info()

a.Discounted_amount(10)
b.Discounted_amount(10)