class Phone:
    def __init__(self, brand, model, price):
        self.brand = brand
        self.model = model
        self.price = price

phone1 = Phone("Vivo x300 pro", "Vivo", 180000)
phone2 = Phone("Galaxy Fold 7", "Samsung", 250000)
phone3 = Phone("Camon 50", "Tecno", 200000)

print(phone1.brand)
print(phone2.model)
print(phone3.price)