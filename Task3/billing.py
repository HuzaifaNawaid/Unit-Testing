def calculate_amount(price, quantity, discount=0, tax=0):
    if price < 0:
        raise ValueError('Price cannot be negative')
    if quantity <= 0:
        raise ValueError('Quantity must be positive')
    if not 0 <= discount <= 100:
        raise ValueError('Invalid discount percentage')
    if tax < 0:
        raise ValueError('Tax cannot be negative')
    subtotal = price * quantity
    net_amount = subtotal - subtotal * discount / 100
    return round(net_amount + net_amount * tax / 100, 2)
