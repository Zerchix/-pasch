products = {
    "Ноутбук": {"price": 50000, "sold": 15},
    "Мышь": {"price": 1000, "sold": 45},
    "Клавиатура": {"price": 2500, "sold": 30},
    "Монитор": {"price": 30000, "sold": 8},
}
best_selling = max(products, key=lambda name: products[name]["sold"])
print(f"Самый продаваемый товар: {best_selling}"
total_revenue = sum(
    item["price"] * item["sold"] for item in products.values()
)
print(f"Общая выручка: {total_revenue}"
most_profitable = max(
    products,
    key=lambda name: products[name]["price"] * products[name]["sold"],
)
print(f"Наибольшая выручка от: {most_profitable}")
