class Product:
    def __init__(self, name, price, category):
        self.name = name
        self.price = price
        self.category = category

product_1 = Product("TV", 2000, "AGD")
product_2 = Product("Radio", 500, "agd")

print(product_1.name)
print(product_1.price)
print(product_1.category)

print("-------------------")

print(product_2.name)
print(product_2.price)
print(product_2.category)