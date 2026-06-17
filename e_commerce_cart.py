class Product:
    def __init__(self, name, price, quantity):
        self.name = name
        self.price = price
        self.quantity = quantity

    def is_available(self):
        return self.quantity > 0

    def reduce_stock(self):
        if self.is_available():
            self.quantity -= 1
            return True
        return False

    def increase_stock(self):
        self.quantity += 1


class User:
    def __init__(self, name):
        self.name = name
        self.cart_items = []

    def add_to_cart(self, product):
        if product.reduce_stock():
            self.cart_items.append(product)
            print(f"{product.name} added to cart.")
        else:
            print(f"{product.name} is not available.")

    def remove_from_cart(self, product):
        if product in self.cart_items:
            self.cart_items.remove(product)
            product.increase_stock()
            print(f"{product.name} removed from cart.")
        else:
            print(f"{product.name} is not in your cart.")

    def calculate_total(self):
        total = 0
        for product in self.cart_items:
            total += product.price
        print(f"Total amount: {total}")
        return total

    def view_cart(self):
        if not self.cart_items:
            print("Cart is empty.")
        else:
            print("Items in cart:")
            for product in self.cart_items:
                print(f"- {product.name} : {product.price}")


# -------- Testing --------

p1 = Product("Laptop", 1000, 2)
p2 = Product("Mouse", 50, 3)

user1 = User("Hadia")

user1.add_to_cart(p1)
user1.add_to_cart(p2)
user1.add_to_cart(p1)   # second laptop
user1.add_to_cart(p1)   # should say not available

user1.view_cart()
user1.calculate_total()

user1.remove_from_cart(p1)
user1.view_cart()
user1.calculate_total()