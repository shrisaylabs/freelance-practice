import json

with open('raw_orders.json') as f:
    data = json.load(f)

paid_orders = []

for order in data['orders']:
    order["customer"]["name"] = order["customer"]["name"].strip().title()
    order["customer"]["email"] = order["customer"]["email"].strip().lower().replace(" ", "")

    if order['status'] == 'paid':
        paid_orders.append(order)

        
    #print(order["customer"]["name"])
    #print(order["customer"]["email"])
#print(json.dumps(paid_orders, indent=2))

with open('paid_orders.json', 'w') as f:
    json.dump(paid_orders, f, indent=2)
        