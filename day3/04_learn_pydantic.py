from pydantic import BaseModel, ValidationError, Field
from typing import Optional


class AmazonProduct(BaseModel):
    product_id: int = Field(gt=0)  # product_id must be greater than 0
    amount: int = Field(gt=0)  # amount must be greater than 0
    quantity: int = Field(gt=0)  # quantity must be greater than 0
    review_count: Optional[int] = None
    description: str


Products = [
    {
        "product_id": 1,
        "amount": 100,
        "quantity": 10,
        "review_count": 5,
        "description": "This is a good product"
    },
    {
        "product_id": 2,
        "amount": -50,  # Negative amount
        "quantity": 5,
        "description": "This is a bad product"
    },
    {
        "product_id": 3,
        "amount": 200,
        "quantity": 0,  # Zero quantity
        "description": "This is another product"
    },
    {
        "product_id": 4,
        "amount": 150,
        #"quantity": 3,
        # Missing review_count (optional)
        #"description": "This is yet another product"
    },
    {
        "product_id": 5,
        "amount": 150,
        "quantity": 3,
        # Missing review_count (optional)
        #"description": "This is yet another product"
    },
    {
        "product_id": -5,
        "amount": 150,
        "quantity": 3,
        # Missing review_count (optional)
        "description": "This is yet another product"
    }
]

for product in Products:
    try:
        validated_product = AmazonProduct(**product)
        print(f"Validated product: {validated_product}")
    except ValidationError as e:
        print(f"Validation error for product {product['product_id']}: {e}")