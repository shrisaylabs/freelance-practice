import json


def clean_orders(input_file, output_file):
    with open(input_file) as f:
        data = json.load(f)

    paid_orders = []

    for order in data["orders"]:
        order["customer"]["name"] = order["customer"]["name"].strip().title()
        order["customer"]["email"] = (
            order["customer"]["email"].strip().lower().replace(" ", "")
        )

        if order["status"] == "paid":
            paid_orders.append(order)

    with open(output_file, "w") as f:
        json.dump(paid_orders, f, indent=2)
