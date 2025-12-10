def process_prices(prices, discount_percent):
    prices2 = []
    for price in prices:
        if price >0:
            prices2.append(price * (discount_percent + 100)/100)
    return prices2
old_prices = [1000, -50, 300, 0, 500]
print (process_prices(old_prices, 20))

