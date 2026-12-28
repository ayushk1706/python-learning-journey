class labour:
    def __init__(self,labour_name,labour_ID,cotton_kg,rate_per_kg=8):
        self.labour_name=labour_name
        self.labour_ID=labour_ID
        self.cotton_kg=cotton_kg
        self.rate_per_kg=rate_per_kg


    def calculate_wage(self):
        Total_wages=self.cotton_kg*self.rate_per_kg
        return Total_wages

    
    def Display_details(self):
        print("......LABOUR DEATILS.......")
        print(f"Name is {self.labour_name}")
        print(f"ID no is {self.labour_ID}")
        print(f"weight in {self.cotton_kg} kg")
        print(f"rupees {self.rate_per_kg}")

        Total_wages=self.calculate_wage()
        print(f"total wages in rupees is {Total_wages}")


a=labour("ayush",123,50)
b=labour("suhani",345,45)

a.Display_details()
b.Display_details()