# Zadanie 1

print("Lista zakupów")

shopping_list = {
    'piekarnia' : ['chleb', 'pączek', 'bułki'],
    'warzywniak' : ['marchew', 'seler', 'rukola'],
    'drogeria' : ['szampon', 'pasta do zębów']
}

quantity = 0

for shop, products_list in shopping_list.items():
   shop = shop.capitalize()
   products_list = [product.upper() for product in products_list]
   print(f"Ide do {shop}, kupuję tu następujące rzeczy:{products_list}")
   quantity += len(products_list)


print(f"W sumie kupuję {quantity} produktów.")
print("Pozdrawiam")