class Product:
    def __init__(self, name, price):
        self.name = name
        self.price = price

class ShoppingCart:
    def __init__(self):
        self.items = []
    
    def add_product(self, product):
        self.items.append(product)
        print(f"✅ Added {product.name}")

    def get_total(self):
        return sum(p.price for p in self.items)

class Order:
    def __init__(self, cart):
        self.cart = cart
        self.discount_percent = 0

    def apply_coupon(self, code):
        if code.upper() == "SAVE10":
            self.discount_percent = 0.10
            print("🎟️ 10% off applied.")
        else:
            print("❌ Invalid coupon.")

    def finalize(self):
        subtotal = self.cart.get_total()
        savings = subtotal * self.discount_percent
        final = subtotal - savings
        print(f"\n--- RECEIPT ---")
        print(f"Subtotal: ${subtotal}")
        print(f"Discount: -${savings}")
        print(f"Total:    ${final}")
        print("----------------")

def main():
    catalog = {
        "1": Product("Laptop", 120000),
        "2": Product("Headphones", 5000),
        "3": Product("Mouse", 950)
    }

    cart = ShoppingCart()

    print("Welcome to the Python Store!")
    for key, prod in catalog.items():
        print(f"{key}: {prod.name} (RS{prod.price})")

    while True:
        choice = input("\nEnter ID to buy (or 'q' to checkout): ")
        if choice.lower() == 'q':
            break
        elif choice in catalog:
            cart.add_product(catalog[choice])
        else:
            print("Invalid choice.")

    if len(cart.items) > 0:
        order = Order(cart)
        want_coupon = input("\nUse coupon? (y/n): ")
        if want_coupon.lower() == 'y':
            code = input("Enter code: ")
            order.apply_coupon(code)

        order.finalize()
    else:
        print("Empty cart.")

if __name__ == "__main__":
    main()