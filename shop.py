class Shop:
    def __init__(self):
        self.cart = []
        self.charges = []      # one (order_id, amount) per charge
        self.delivered = []    # order_ids

    def add(self, price):
        if not isinstance(price, int) or price < 1:
            raise ValueError("price must be a whole number of at least 1")
        self.cart.append(price)

    def total(self):
        return sum(self.cart)

    def is_paid(self, order_id):
        return any(paid == order_id for paid, _ in self.charges)

    def pay(self, order_id, success=True):
        if not success or not self.cart:   # failed or empty cart
            return False
        if not self.is_paid(order_id):   # never charge twice
            self.charges.append((order_id, self.total()))
        return True

    def deliver(self, order_id):
        if self.is_paid(order_id) and order_id not in self.delivered:
            self.delivered.append(order_id)
