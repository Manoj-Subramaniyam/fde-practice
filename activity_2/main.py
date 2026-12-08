from fastapi import FastAPI,HTTPException
app = FastAPI()


def read_csv_file(file_path):
    """
    Reads a CSV file and returns its contents as a list of dictionaries.
    
    Args:
        file_path (str): The path to the CSV file."""
    import csv
    with open(file_path, mode='r', newline='', encoding='utf-8') as csvfile:
        reader = csv.DictReader(csvfile)
        data = [row for row in reader]  
        
    return data
#product_name cannot be empty
def validate_product_name(product_name):
    """
    Validates that the product name is not empty.
    
    Args:
        product_name (str): The product name to validate.
        """
    if not product_name or not product_name.strip():
        return False, "Product name cannot be empty."
    return True, "Product name is valid."

#category cannot be empty
def validate_category(category):
    """
    Validates that the category is not empty.
    
    Args:
        category (str): The category to validate.
        """
    if not category or not category.strip():
        return False, "Category cannot be empty."
    return True, "Category is valid."

#product_name must be unique (case-insensitive) across inventory rows.
def validate_unique_product_name(product_name, inventory):
    """
    Validates that the product name is unique (case-insensitive) across inventory rows.
    
    Args:
        product_name (str): The product name to validate.
        inventory (list): The list of inventory rows (dictionaries).
        """
    for row in inventory:
        if row['product_name'].strip().lower() == product_name.strip().lower():
            return False, "Product name must be unique."
    return True, "Product name is unique."

#unit_price must be greater than 0 (allow up to two decimal places)
def validate_unit_price(unit_price):
    """
    Validates that the unit price is greater than 0 and allows up to two decimal places.
    
    Args:
        unit_price (float): The unit price to validate.
        """
    if unit_price <= 0:
        return False, "Unit price must be greater than 0."
    if not isinstance(unit_price, (int, float)):
        return False, "Unit price must be a number."
    if round(unit_price, 2) != unit_price:
        return False, "Unit price can have up to two decimal places."
    return True, "Unit price is valid."

#quantity must be a non-negative integer.
def validate_quantity(quantity):
    """
    Validates that the quantity is a non-negative integer.
    
    Args:
        quantity (int): The quantity to validate.
        """
    if not isinstance(quantity, int) or quantity < 0:
        return False, "Quantity must be a non-negative integer."
    return True, "Quantity is valid."

#reorder_level must be a non-negative integer.
def validate_reorder_level(reorder_level):
    """
    Validates that the reorder level is a non-negative integer.
    
    Args:
        reorder_level (int): The reorder level to validate.
        """
    if not isinstance(reorder_level, int) or reorder_level < 0:
        return False, "Reorder level must be a non-negative integer."
    return True, "Reorder level is valid."

#A product is low stock when quantity <= reorder_level.
def is_low_stock(quantity, reorder_level):
    """
    Determines if a product is low stock based on its quantity and reorder level.
    
    Args:
        quantity (int): The current quantity of the product.
        reorder_level (int): The reorder level of the product.
    """
    return quantity <= reorder_level



''' GET /products
   Return all products.
   Optional query parameters:
   - category: exact category match, case-insensitive
   - low_stock: true or false
   Example: GET /products?low_stock=true
   If low_stock=false, return only products that are NOT low stock.
   '''
@app.get("/products")
def get_products(category: str = None, low_stock: bool = None):
    inventory = read_csv_file("inventory.csv")
    filtered_inventory = inventory

    if category:
        filtered_inventory = [product for product in filtered_inventory if product['category'].strip().lower() == category.strip().lower()]

    if low_stock is not None:
        filtered_inventory = [product for product in filtered_inventory if is_low_stock(int(product['quantity']), int(product['reorder_level'])) == low_stock]

    return filtered_inventory



'''GET /products/{product_id}
   Return the requested product; 404 if missing.'''
@app.get("/products/{product_id}")
def get_product(product_id: str):
    inventory = read_csv_file("inventory.csv")
    for product in inventory:
        if product['product_id'] == product_id:
            return product
    raise HTTPException(status_code=404, detail="Product not found")



'''POST /products
   Add a product and write it to inventory.csv.
   Generate a unique product_id on the server.
   Input example:
   {"product_name":"Webcam","category":"Accessories","unit_price":2200,"quantity":10,"reorder_level":3}
   Return 201 Created. Return 409 for duplicate product_name.
'''
@app.post("/products")
def add_product(product: dict):
    inventory = read_csv_file("inventory.csv")

    # Validate product_name
    is_valid, message = validate_product_name(product.get('product_name'))
    if not is_valid:
        raise HTTPException(status_code=400, detail=message)

    # Validate category
    is_valid, message = validate_category(product.get('category'))
    if not is_valid:
        raise HTTPException(status_code=400, detail=message)

    # Validate unique product_name
    is_valid, message = validate_unique_product_name(product.get('product_name'), inventory)
    if not is_valid:
        raise HTTPException(status_code=409, detail=message)

    # Validate unit_price
    is_valid, message = validate_unit_price(product.get('unit_price'))
    if not is_valid:
        raise HTTPException(status_code=400, detail=message)

    # Validate quantity
    is_valid, message = validate_quantity(product.get('quantity'))
    if not is_valid:
        raise HTTPException(status_code=400, detail=message)

    # Validate reorder_level
    is_valid, message = validate_reorder_level(product.get('reorder_level'))
    if not is_valid:
        raise HTTPException(status_code=400, detail=message)

   # Generate unique enrollment_id incremented from the last enrollment_id in the CSV file. If no records exist, start with "1".
    if inventory:
        last_product_id = max(int(item['product_id']) for item in inventory)
        product_id = str(last_product_id + 1)
    else:
        product_id = "1"

    new_product = {
        "product_id": product_id,
        "product_name": product['product_name'],
        "category": product['category'],
        "unit_price": product['unit_price'],
        "quantity": product['quantity'],
        "reorder_level": product['reorder_level']
    }

    # Append the new product to the inventory and write to CSV
    inventory.append(new_product)
    
    import csv
    with open("inventory.csv", mode='w', newline='', encoding='utf-8') as csvfile:
        fieldnames = ["product_id", "product_name", "category", "unit_price", "quantity", "reorder_level"]
        writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
        
        writer.writeheader()
        for item in inventory:
            writer.writerow(item)

    return {"message": "Product added successfully", "product_id": product_id}


'''PUT /products/{product_id}
   Replace all editable product fields: product_name, category, unit_price, quantity, reorder_level.
   Preserve product_id. All fields are mandatory.
   Return 200 OK, or 404 if missing.
   '''
@app.put("/products/{product_id}")
def update_product(product_id: str, updated_product: dict):
    if not all(field in updated_product for field in ["product_name", "category", "unit_price", "quantity", "reorder_level"]):
        raise HTTPException(status_code=404, detail="All fields are mandatory: product_name, category, unit_price, quantity, reorder_level")
    
    inventory = read_csv_file("inventory.csv")
    product_to_update = None

    for product in inventory:
        if product['product_id'] == product_id:
            product_to_update = product
            break

    if not product_to_update:
        raise HTTPException(status_code=404, detail="Product not found")

    # Validate product_name
    is_valid, message = validate_product_name(updated_product.get('product_name'))
    if not is_valid:
        raise HTTPException(status_code=400, detail=message)

    # Validate category
    is_valid, message = validate_category(updated_product.get('category'))
    if not is_valid:
        raise HTTPException(status_code=400, detail=message)

    # Validate unique product_name (excluding the current product)
    is_valid, message = validate_unique_product_name(updated_product.get('product_name'), [p for p in inventory if p['product_id'] != product_id])
    if not is_valid:
        raise HTTPException(status_code=409, detail=message)

    # Validate unit_price
    is_valid, message = validate_unit_price(updated_product.get('unit_price'))
    if not is_valid:
        raise HTTPException(status_code=400, detail=message)

    # Validate quantity
    is_valid, message = validate_quantity(updated_product.get('quantity'))
    if not is_valid:
        raise HTTPException(status_code=400, detail=message)

    # Validate reorder_level
    is_valid, message = validate_reorder_level(updated_product.get('reorder_level'))
    if not is_valid:
        raise HTTPException(status_code=400, detail=message)

    # Update the product fields
    product_to_update.update({
        "product_name": updated_product['product_name'],
        "category": updated_product['category'],
        "unit_price": updated_product['unit_price'],
        "quantity": updated_product['quantity'],
        "reorder_level": updated_product['reorder_level']
    })

    # Write the updated inventory back to CSV
    import csv
    with open("inventory.csv", mode='w', newline='', encoding='utf-8') as csvfile:
        fieldnames = ["product_id", "product_name", "category", "unit_price", "quantity", "reorder_level"]
        writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
        
        writer.writeheader()
        for item in inventory:
            writer.writerow(item)

    return {"message": "Product updated successfully", "product_id": product_id}



'''PATCH /products/{product_id}
   Update only the supplied fields.
   Example: {"unit_price":2400,"reorder_level":4}
   Do not overwrite fields that were not supplied.
   Return 200 OK, or 404 if missing.'''
@app.patch("/products/{product_id}")
def patch_product(product_id: str, updated_fields: dict):
    inventory = read_csv_file("inventory.csv")
    product_to_update = None

    for product in inventory:
        if product['product_id'] == product_id:
            product_to_update = product
            break

    if not product_to_update:
        raise HTTPException(status_code=404, detail="Product not found")

    # Validate and update only the supplied fields
    for field, value in updated_fields.items():
        if field == "product_name":
            is_valid, message = validate_product_name(value)
            if not is_valid:
                raise HTTPException(status_code=400, detail=message)
            is_valid, message = validate_unique_product_name(value, [p for p in inventory if p['product_id'] != product_id])
            if not is_valid:
                raise HTTPException(status_code=409, detail=message)
            product_to_update[field] = value

        elif field == "category":
            is_valid, message = validate_category(value)
            if not is_valid:
                raise HTTPException(status_code=400, detail=message)
            product_to_update[field] = value

        elif field == "unit_price":
            is_valid, message = validate_unit_price(value)
            if not is_valid:
                raise HTTPException(status_code=400, detail=message)
            product_to_update[field] = value

        elif field == "quantity":
            is_valid, message = validate_quantity(value)
            if not is_valid:
                raise HTTPException(status_code=400, detail=message)
            product_to_update[field] = value

        elif field == "reorder_level":
            is_valid, message = validate_reorder_level(value)
            if not is_valid:
                raise HTTPException(status_code=400, detail=message)
            product_to_update[field] = value

    # Write the updated inventory back to CSV
    import csv
    with open("inventory.csv", mode='w', newline='', encoding='utf-8') as csvfile:
        fieldnames = ["product_id", "product_name", "category", "unit_price", "quantity", "reorder_level"]
        writer = csv.DictWriter(csvfile, fieldnames=fieldnames)

        writer.writeheader()
        for item in inventory:
            writer.writerow(item)

    return {"message": "Product updated successfully", "product_id": product_id}



'''DELETE /products/{product_id}
   Remove a product from the CSV only when quantity = 0.
   Return 204 No Content on success; 409 if stock remains; 404 if not found.'''
@app.delete("/products/{product_id}")
def delete_product(product_id: str):
    inventory = read_csv_file("inventory.csv")
    product_to_delete = None

    for product in inventory:
        if product['product_id'] == product_id:
            product_to_delete = product
            break

    if not product_to_delete:
        raise HTTPException(status_code=404, detail="Product not found")

    if int(product_to_delete['quantity']) > 0:
        raise HTTPException(status_code=409, detail="Cannot delete product with remaining stock")

    # Remove the product from the inventory
    inventory.remove(product_to_delete)

    # Write the updated inventory back to CSV
    import csv
    with open("inventory.csv", mode='w', newline='', encoding='utf-8') as csvfile:
        fieldnames = ["product_id", "product_name", "category", "unit_price", "quantity", "reorder_level"]
        writer = csv.DictWriter(csvfile, fieldnames=fieldnames)

        writer.writeheader()
        for item in inventory:
            writer.writerow(item)

    return {"message": "Product deleted successfully"}



'''POST /products/{product_id}/sell
   Input: {"quantity":3}
   Subtract the sold quantity from available stock and persist the new quantity.
   If requested quantity exceeds available stock, return 409 Conflict and do not modify the CSV.
   Return 200 OK with product_id, sold_quantity, remaining_quantity, and total_amount (quantity sold x unit_price).'''
@app.post("/products/{product_id}/sell")
def sell_product(product_id: str, sale: dict):
    if 'quantity' not in sale:
        raise HTTPException(status_code=400, detail="Quantity is required for selling a product")

    sale_quantity = sale['quantity']
    if not isinstance(sale_quantity, int) or sale_quantity <= 0:
        raise HTTPException(status_code=400, detail="Quantity must be a positive integer")

    inventory = read_csv_file("inventory.csv")
    product_to_sell = None

    for product in inventory:
        if product['product_id'] == product_id:
            product_to_sell = product
            break

    if not product_to_sell:
        raise HTTPException(status_code=404, detail="Product not found")

    available_quantity = int(product_to_sell['quantity'])
    if sale_quantity > available_quantity:
        raise HTTPException(status_code=409, detail="Requested quantity exceeds available stock")

    # Update the quantity and calculate total amount
    remaining_quantity = available_quantity - sale_quantity
    total_amount = sale_quantity * float(product_to_sell['unit_price'])

    product_to_sell['quantity'] = remaining_quantity

    # Write the updated inventory back to CSV
    import csv
    with open("inventory.csv", mode='w', newline='', encoding='utf-8') as csvfile:
        fieldnames = ["product_id", "product_name", "category", "unit_price", "quantity", "reorder_level"]
        writer = csv.DictWriter(csvfile, fieldnames=fieldnames)

        writer.writeheader()
        for item in inventory:
            writer.writerow(item)

    return {
        "product_id": product_id,
        "sold_quantity": sale_quantity,
        "remaining_quantity": remaining_quantity,
        "total_amount": total_amount
    }



'''POST /products/{product_id}/restock
   Input: {"quantity":10}
   Add the quantity to current stock and save the result.
   Return 200 OK with product_id, added_quantity, and new_quantity.'''
@app.post("/products/{product_id}/restock")
def restock_product(product_id: str, restock: dict):
    if 'quantity' not in restock:
        raise HTTPException(status_code=400, detail="Quantity is required for restocking a product")

    restock_quantity = restock['quantity']
    if not isinstance(restock_quantity, int) or restock_quantity <= 0:
        raise HTTPException(status_code=400, detail="Quantity must be a positive integer")

    inventory = read_csv_file("inventory.csv")
    product_to_restock = None

    for product in inventory:
        if product['product_id'] == product_id:
            product_to_restock = product
            break

    if not product_to_restock:
        raise HTTPException(status_code=404, detail="Product not found")

    # Update the quantity
    new_quantity = int(product_to_restock['quantity']) + restock_quantity
    product_to_restock['quantity'] = new_quantity

    # Write the updated inventory back to CSV
    import csv
    with open("inventory.csv", mode='w', newline='', encoding='utf-8') as csvfile:
        fieldnames = ["product_id", "product_name", "category", "unit_price", "quantity", "reorder_level"]
        writer = csv.DictWriter(csvfile, fieldnames=fieldnames)

        writer.writeheader()
        for item in inventory:
            writer.writerow(item)

    return {
        "product_id": product_id,
        "added_quantity": restock_quantity,
        "new_quantity": new_quantity
    }