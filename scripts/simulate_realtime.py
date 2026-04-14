"""
Simulateur temps réel pour Eventstream Fabric
"""
import json
import random
import time
from datetime import datetime

STORES = [
    {"store_id": "PS-A6-SOUTH", "type": "Express", "zone": "Highway"},
    {"store_id": "PS-A6-NORTH", "type": "Express", "zone": "Highway"},
    {"store_id": "RS-A6-SOUTH", "type": "Premium", "zone": "Highway"},
    {"store_id": "PS-A1-EAST", "type": "Express", "zone": "Highway"},
    {"store_id": "PS-HUB-EAST", "type": "Express", "zone": "Hub"},
    {"store_id": "RS-HUB-CENTRAL", "type": "Premium", "zone": "Hub"},
]

PRODUCTS_EXPRESS = [
    {"product_id": "DRINK-001", "name": "Spring Water 50cl", "price": 2.50},
    {"product_id": "DRINK-003", "name": "Cola Classic 33cl", "price": 3.50},
    {"product_id": "SNACK-001", "name": "Classic Sandwich", "price": 5.50},
    {"product_id": "SNACK-004", "name": "Chips Original", "price": 2.50},
    {"product_id": "DRINK-007", "name": "Espresso Coffee", "price": 2.80},
    {"product_id": "PRESS-001", "name": "Daily News", "price": 2.50},
]

PRODUCTS_PREMIUM = [
    {"product_id": "COSM-001", "name": "Signature Perfume 50ml", "price": 79.00},
    {"product_id": "REG-002", "name": "Local Wine Bottle", "price": 18.50},
    {"product_id": "REG-006", "name": "Artisan Cheese Selection", "price": 22.00},
    {"product_id": "COSM-002", "name": "Classic Cologne 60ml", "price": 69.00},
]

def generate_transaction():
    store = random.choice(STORES)
    products = PRODUCTS_PREMIUM if store["type"] == "Premium" else PRODUCTS_EXPRESS
    product = random.choice(products)
    quantity = random.choices([1, 2, 3], weights=[0.75, 0.20, 0.05])[0]
    
    return {
        "transaction_id": f"RT-{datetime.now().strftime('%Y%m%d%H%M%S')}-{random.randint(1000, 9999)}",
        "event_time": datetime.utcnow().isoformat() + "Z",
        "store_id": store["store_id"],
        "store_type": store["type"],
        "store_zone": store["zone"],
        "product_id": product["product_id"],
        "product_name": product["name"],
        "quantity": quantity,
        "unit_price": product["price"],
        "total_amount": round(product["price"] * quantity, 2),
        "payment_method": random.choice(["Card", "Card", "Card", "Mobile", "Mobile"])
    }

def simulate_console(interval=2, duration_min=5):
    print(f"Starting simulation - {duration_min} minutes")
    print("-" * 80)
    
    end_time = time.time() + (duration_min * 60)
    count = 0
    
    while time.time() < end_time:
        txn = generate_transaction()
        count += 1
        print(f"[{count:04d}] {txn['event_time'][:19]} | {txn['store_id']:18} | {txn['product_name']:25} | {txn['total_amount']:7.2f} EUR")
        time.sleep(interval * random.uniform(0.5, 1.5))
    
    print("-" * 80)
    print(f"Done: {count} transactions")

def simulate_eventhub(conn_str, hub_name, interval=1, duration_min=10):
    try:
        from azure.eventhub import EventHubProducerClient, EventData
    except ImportError:
        print("Install: pip install azure-eventhub")
        return
    
    producer = EventHubProducerClient.from_connection_string(conn_str, eventhub_name=hub_name)
    print(f"Sending to Event Hub: {hub_name}")
    
    end_time = time.time() + (duration_min * 60)
    count = 0
    
    with producer:
        while time.time() < end_time:
            txn = generate_transaction()
            batch = producer.create_batch()
            batch.add(EventData(json.dumps(txn)))
            producer.send_batch(batch)
            count += 1
            print(f"[{count}] Sent: {txn['transaction_id']}")
            time.sleep(interval * random.uniform(0.5, 1.5))
    
    print(f"Done: {count} events sent")

if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument("--mode", choices=["console", "eventhub"], default="console")
    parser.add_argument("--interval", type=float, default=2)
    parser.add_argument("--duration", type=int, default=5)
    parser.add_argument("--connection-string", help="Event Hub connection string")
    parser.add_argument("--eventhub-name", help="Event Hub name")
    args = parser.parse_args()
    
    if args.mode == "console":
        simulate_console(args.interval, args.duration)
    else:
        simulate_eventhub(args.connection_string, args.eventhub_name, args.interval, args.duration)
