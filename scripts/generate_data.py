"""
Générateur de données fictives - Retail multi-sites
Scénario : réseau de boutiques PitStop & Regional Select
"""
import csv
import random
from datetime import datetime, timedelta
from pathlib import Path

OUTPUT_DIR = Path(__file__).parent.parent / "data" / "raw"
NUM_DAYS = 30
TRANSACTIONS_PER_DAY_PER_STORE = 150

# ============================================
# BOUTIQUES
# ============================================
STORES = [
    {"store_id": "PS-A6-SOUTH", "name": "PitStop A6 Sud", "region": "Sud-Est", "type": "Express", "zone": "Highway"},
    {"store_id": "PS-A6-NORTH", "name": "PitStop A6 Nord", "region": "Centre", "type": "Express", "zone": "Highway"},
    {"store_id": "RS-A6-SOUTH", "name": "Regional Select A6 Sud", "region": "Sud-Est", "type": "Premium", "zone": "Highway"},
    {"store_id": "PS-A1-EAST", "name": "PitStop A1 Est", "region": "Nord", "type": "Express", "zone": "Highway"},
    {"store_id": "RS-A1-WEST", "name": "Regional Select A1 Ouest", "region": "Nord", "type": "Premium", "zone": "Highway"},
    {"store_id": "PS-A10-CENTRAL", "name": "PitStop A10 Centre", "region": "Ouest", "type": "Express", "zone": "Highway"},
    {"store_id": "PS-HUB-EAST", "name": "PitStop Hub Est", "region": "Est", "type": "Express", "zone": "Hub"},
    {"store_id": "RS-HUB-CENTRAL", "name": "Regional Select Hub Central", "region": "Centre", "type": "Premium", "zone": "Hub"},
    {"store_id": "PS-METRO-NORTH", "name": "PitStop Metro Nord", "region": "Nord", "type": "Express", "zone": "Urban"},
    {"store_id": "PS-METRO-SOUTH", "name": "PitStop Metro Sud", "region": "Sud", "type": "Express", "zone": "Urban"},
]

# ============================================
# PRODUITS
# ============================================
PRODUCTS = [
    # Presse & Magazines
    {"product_id": "PRESS-001", "name": "Daily News", "category": "Press", "subcategory": "Newspaper", "price": 2.50},
    {"product_id": "PRESS-002", "name": "Sports Weekly", "category": "Press", "subcategory": "Magazine", "price": 4.50},
    {"product_id": "PRESS-003", "name": "Business Today", "category": "Press", "subcategory": "Magazine", "price": 5.90},
    {"product_id": "PRESS-004", "name": "Travel Guide", "category": "Press", "subcategory": "Guide", "price": 8.90},
    
    # Snacks
    {"product_id": "SNACK-001", "name": "Classic Sandwich", "category": "Food", "subcategory": "Sandwich", "price": 5.50},
    {"product_id": "SNACK-002", "name": "Chicken Wrap", "category": "Food", "subcategory": "Sandwich", "price": 6.20},
    {"product_id": "SNACK-003", "name": "Caesar Salad", "category": "Food", "subcategory": "Salad", "price": 7.90},
    {"product_id": "SNACK-004", "name": "Chips Original", "category": "Food", "subcategory": "Chips", "price": 2.50},
    {"product_id": "SNACK-005", "name": "Chocolate Bar", "category": "Food", "subcategory": "Candy", "price": 2.10},
    {"product_id": "SNACK-006", "name": "Mixed Nuts", "category": "Food", "subcategory": "Snack", "price": 4.50},
    {"product_id": "SNACK-007", "name": "Fresh Croissant", "category": "Food", "subcategory": "Bakery", "price": 2.20},
    {"product_id": "SNACK-008", "name": "Energy Bar", "category": "Food", "subcategory": "Snack", "price": 3.20},
    
    # Boissons
    {"product_id": "DRINK-001", "name": "Spring Water 50cl", "category": "Beverages", "subcategory": "Water", "price": 2.50},
    {"product_id": "DRINK-002", "name": "Sparkling Water 50cl", "category": "Beverages", "subcategory": "Water", "price": 2.80},
    {"product_id": "DRINK-003", "name": "Cola Classic 33cl", "category": "Beverages", "subcategory": "Soda", "price": 3.50},
    {"product_id": "DRINK-004", "name": "Cola Zero 33cl", "category": "Beverages", "subcategory": "Soda", "price": 3.50},
    {"product_id": "DRINK-005", "name": "Orange Juice 25cl", "category": "Beverages", "subcategory": "Juice", "price": 3.20},
    {"product_id": "DRINK-006", "name": "Energy Drink 25cl", "category": "Beverages", "subcategory": "Energy", "price": 3.90},
    {"product_id": "DRINK-007", "name": "Espresso Coffee", "category": "Beverages", "subcategory": "Coffee", "price": 2.80},
    {"product_id": "DRINK-008", "name": "Latte Coffee", "category": "Beverages", "subcategory": "Coffee", "price": 4.50},
    
    # Produits Régionaux (Premium)
    {"product_id": "REG-001", "name": "Artisan Honey 250g", "category": "Regional", "subcategory": "Food", "price": 12.90},
    {"product_id": "REG-002", "name": "Local Wine Bottle", "category": "Regional", "subcategory": "Wine", "price": 18.50},
    {"product_id": "REG-003", "name": "Gourmet Biscuits Box", "category": "Regional", "subcategory": "Food", "price": 9.90},
    {"product_id": "REG-004", "name": "Premium Olive Oil 50cl", "category": "Regional", "subcategory": "Food", "price": 15.90},
    {"product_id": "REG-005", "name": "Craft Beer Pack", "category": "Regional", "subcategory": "Beer", "price": 12.50},
    {"product_id": "REG-006", "name": "Artisan Cheese Selection", "category": "Regional", "subcategory": "Food", "price": 22.00},
    
    # Cosmétiques (Premium)
    {"product_id": "COSM-001", "name": "Signature Perfume 50ml", "category": "Cosmetics", "subcategory": "Perfume", "price": 79.00},
    {"product_id": "COSM-002", "name": "Classic Cologne 60ml", "category": "Cosmetics", "subcategory": "Perfume", "price": 69.00},
    {"product_id": "COSM-003", "name": "Luxury Face Cream", "category": "Cosmetics", "subcategory": "Skincare", "price": 45.00},
    {"product_id": "COSM-004", "name": "Premium Lip Balm Set", "category": "Cosmetics", "subcategory": "Skincare", "price": 18.00},
    
    # Accessoires voyage
    {"product_id": "ACC-001", "name": "Universal Adapter", "category": "Accessories", "subcategory": "Tech", "price": 15.00},
    {"product_id": "ACC-002", "name": "Travel Pillow", "category": "Accessories", "subcategory": "Comfort", "price": 19.00},
    {"product_id": "ACC-003", "name": "Sleep Mask", "category": "Accessories", "subcategory": "Comfort", "price": 12.00},
    {"product_id": "ACC-004", "name": "USB-C Charger", "category": "Accessories", "subcategory": "Tech", "price": 25.00},
    {"product_id": "ACC-005", "name": "Earbuds Basic", "category": "Accessories", "subcategory": "Tech", "price": 18.00},
    {"product_id": "ACC-006", "name": "Toiletry Bag", "category": "Accessories", "subcategory": "Bags", "price": 22.00},
    {"product_id": "ACC-007", "name": "Sunglasses Classic", "category": "Accessories", "subcategory": "Fashion", "price": 35.00},
    {"product_id": "ACC-008", "name": "Travel Umbrella", "category": "Accessories", "subcategory": "Essentials", "price": 14.00},
]

def get_product_weights(store_type):
    """Probabilités selon le type de boutique"""
    if store_type == "Premium":
        return {
            "Press": 0.05, "Food": 0.15, "Beverages": 0.15,
            "Regional": 0.30, "Cosmetics": 0.25, "Accessories": 0.10
        }
    else:  # Express
        return {
            "Press": 0.20, "Food": 0.30, "Beverages": 0.35,
            "Regional": 0.03, "Cosmetics": 0.02, "Accessories": 0.10
        }

def get_hourly_traffic(hour, zone):
    """Multiplicateur de trafic selon l'heure et la zone"""
    if zone == "Highway":
        # Pics : départs vacances matin, retours soir
        traffic = {
            0: 0.2, 1: 0.1, 2: 0.1, 3: 0.1, 4: 0.2, 5: 0.4,
            6: 0.8, 7: 1.2, 8: 1.4, 9: 1.3, 10: 1.2, 11: 1.3,
            12: 1.5, 13: 1.4, 14: 1.3, 15: 1.2, 16: 1.3, 17: 1.5,
            18: 1.4, 19: 1.2, 20: 0.9, 21: 0.6, 22: 0.4, 23: 0.3
        }
    elif zone == "Hub":
        # Centre de transit : pics matin et soir
        traffic = {
            0: 0.1, 1: 0.05, 2: 0.05, 3: 0.1, 4: 0.3, 5: 0.6,
            6: 1.2, 7: 1.6, 8: 1.4, 9: 1.0, 10: 0.9, 11: 1.0,
            12: 1.2, 13: 1.0, 14: 0.9, 15: 1.0, 16: 1.2, 17: 1.5,
            18: 1.6, 19: 1.3, 20: 0.8, 21: 0.5, 22: 0.3, 23: 0.2
        }
    else:  # Urban
        traffic = {
            0: 0.1, 1: 0.05, 2: 0.05, 3: 0.05, 4: 0.1, 5: 0.3,
            6: 0.7, 7: 1.4, 8: 1.6, 9: 1.2, 10: 0.9, 11: 1.0,
            12: 1.3, 13: 1.1, 14: 0.9, 15: 1.0, 16: 1.2, 17: 1.5,
            18: 1.6, 19: 1.3, 20: 0.9, 21: 0.5, 22: 0.3, 23: 0.2
        }
    return traffic.get(hour, 0.5)

def generate_stores():
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    filepath = OUTPUT_DIR / "dim_stores.csv"
    
    with open(filepath, 'w', newline='', encoding='utf-8') as f:
        writer = csv.DictWriter(f, fieldnames=["store_id", "name", "region", "type", "zone"])
        writer.writeheader()
        writer.writerows(STORES)
    
    print(f"[OK] {filepath.name} ({len(STORES)} stores)")

def generate_products():
    filepath = OUTPUT_DIR / "dim_products.csv"
    
    with open(filepath, 'w', newline='', encoding='utf-8') as f:
        writer = csv.DictWriter(f, fieldnames=["product_id", "name", "category", "subcategory", "price"])
        writer.writeheader()
        writer.writerows(PRODUCTS)
    
    print(f"[OK] {filepath.name} ({len(PRODUCTS)} products)")

def generate_sales():
    filepath = OUTPUT_DIR / "fact_sales.csv"
    
    end_date = datetime.now().replace(hour=0, minute=0, second=0, microsecond=0)
    start_date = end_date - timedelta(days=NUM_DAYS)
    
    transactions = []
    transaction_id = 1
    
    # Grouper produits par catégorie
    products_by_category = {}
    for p in PRODUCTS:
        cat = p["category"]
        if cat not in products_by_category:
            products_by_category[cat] = []
        products_by_category[cat].append(p)
    
    current_date = start_date
    while current_date < end_date:
        is_weekend = current_date.weekday() >= 5
        weekend_boost = 1.4 if is_weekend else 1.0
        
        for store in STORES:
            weights = get_product_weights(store["type"])
            daily_txn = int(TRANSACTIONS_PER_DAY_PER_STORE * weekend_boost * random.uniform(0.8, 1.2))
            
            for _ in range(daily_txn):
                hour = random.choices(range(24), weights=[get_hourly_traffic(h, store["zone"]) for h in range(24)])[0]
                minute = random.randint(0, 59)
                second = random.randint(0, 59)
                timestamp = current_date.replace(hour=hour, minute=minute, second=second)
                
                # Sélection catégorie puis produit
                categories = list(weights.keys())
                cat_weights = [weights[c] for c in categories]
                selected_category = random.choices(categories, weights=cat_weights)[0]
                
                if selected_category in products_by_category and products_by_category[selected_category]:
                    product = random.choice(products_by_category[selected_category])
                    quantity = random.choices([1, 2, 3], weights=[0.7, 0.25, 0.05])[0]
                    
                    transactions.append({
                        "transaction_id": f"TXN-{transaction_id:08d}",
                        "timestamp": timestamp.isoformat(),
                        "store_id": store["store_id"],
                        "product_id": product["product_id"],
                        "quantity": quantity,
                        "unit_price": product["price"],
                        "total_amount": round(product["price"] * quantity, 2),
                        "payment_method": random.choice(["Card", "Card", "Card", "Cash", "Mobile", "Mobile"])
                    })
                    transaction_id += 1
        
        current_date += timedelta(days=1)
    
    transactions.sort(key=lambda x: x["timestamp"])
    
    with open(filepath, 'w', newline='', encoding='utf-8') as f:
        writer = csv.DictWriter(f, fieldnames=[
            "transaction_id", "timestamp", "store_id", "product_id", 
            "quantity", "unit_price", "total_amount", "payment_method"
        ])
        writer.writeheader()
        writer.writerows(transactions)
    
    print(f"[OK] {filepath.name} ({len(transactions)} transactions)")

if __name__ == "__main__":
    print("Generating retail demo data...")
    print(f"Period: {NUM_DAYS} days\n")
    generate_stores()
    generate_products()
    generate_sales()
    print("\nDone!")
