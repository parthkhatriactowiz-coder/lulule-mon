import json, os


def read_json_file(file_path):
    with open(file_path, "r") as f:
        return json.loads(f.read())


products = read_json_file(
    "C:/Users/parth.khatri/Desktop/github/lulule-mon/lululemon.json"
)


product_data = []

total_variants = len(products.get("hasVariant", []))
print(f"Total Variants: {total_variants}")

for product in products.get("hasVariant", []):
    product_info = {}

    # These belong to get PRODUCT URL
    product_url = product.get("url", "")
    product_info["url"] = product_url

    # These belong to get PRODUCT ID
    product_id = product.get("sku", "")
    product_info["id"] = product_id

    # These belong to get PRODUCT NAME
    product_name = product.get("name", "")
    product_info["name"] = product_name

    # These Loop belongs to PRICE LOOP
    for offer in product.get("offers"):
        product_price = offer.get("price", 0.0)
        if product_price:
            product_info["price"] = product_price

    product_data.append(product_info)

    # These belong to get PRODUCT COLOR
    product_color = product.get("color", "")
    product_info["color"] = product_color

    # These belong to get PRODUCT SIZE
    product_size = product.get("size", "")
    product_info["size"] = product_size

# print(json.dumps(product_data, indent=4))

output_file = os.path.join(os.path.dirname(__file__), "products.json")

with open(output_file, "w", encoding="utf-8") as file:
    json.dump(product_data, file, indent=4)
