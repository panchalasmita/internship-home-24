# from fastapi import FastAPI
# from fastapi.middleware.cors import CORSMiddleware

# app = FastAPI()

# # Allow React frontend
# app.add_middleware(
#     CORSMiddleware,
#     allow_origins=["*"],
#     allow_credentials=True,
#     allow_methods=["*"],
#     allow_headers=["*"],
# )

# products = [
#     {
#         "id": 1,
#         "name": "Laptop",
#         "price": 55000,
#         "category": "Electronics",
#         "description": "High performance laptop",
#         "image": "products = [
#     {
#         "id": 1,
#         "name": "Laptop",
#         "price": 55000,
#         "category": "Electronics",
#         "description": "High performance laptop",
#         "image": "https://picsum.photos/300/220?random=1",
#         "stock": 10
#     },
#     {
#         "id": 2,
#         "name": "Mobile",
#         "price": 25000,
#         "category": "Electronics",
#         "description": "Latest smartphone",
#         "image": "https://picsum.photos/300/220?random=2",
#         "stock": 15
#     },
#     {
#         "id": 3,
#         "name": "Headphones",
#         "price": 2000,
#         "category": "Accessories",
#         "description": "Wireless headphones",
#         "image": "https://picsum.photos/300/220?random=3",
#         "stock": 25
#     }
# ]",
#         "stock": 10
#     },
#     {
#         "id": 2,
#         "name": "Mobile",
#         "price": 25000,
#         "category": "Electronics",
#         "description": "Latest smartphone",
#         "image": "https://via.placeholder.com/200",
#         "stock": 15
#     },
#     {
#         "id": 3,
#         "name": "Headphones",
#         "price": 2000,
#         "category": "Accessories",
#         "description": "Wireless headphones",
#         "image": "https://via.placeholder.com/200",
#         "stock": 25
#     },
#     {
#         "id": 4,
#         "name": "Keyboard",
#         "price": 1500,
#         "category": "Accessories",
#         "description": "Mechanical keyboard",
#         "image": "https://via.placeholder.com/200",
#         "stock": 20
#     },
#     {
#         "id": 5,
#         "name": "Mouse",
#         "price": 800,
#         "category": "Accessories",
#         "description": "Gaming mouse",
#         "image": "https://via.placeholder.com/200",
#         "stock": 30
#     },
#     {
#         "id": 6,
#         "name": "Watch",
#         "price": 3000,
#         "category": "Fashion",
#         "description": "Smart watch",
#         "image": "https://via.placeholder.com/200",
#         "stock": 12
#     },
#     {
#         "id": 7,
#         "name": "Shoes",
#         "price": 2500,
#         "category": "Fashion",
#         "description": "Running shoes",
#         "image": "https://via.placeholder.com/200",
#         "stock": 18
#     },
#     {
#         "id": 8,
#         "name": "Bag",
#         "price": 1200,
#         "category": "Fashion",
#         "description": "Travel backpack",
#         "image": "https://via.placeholder.com/200",
#         "stock": 22
#     },
#     {
#         "id": 9,
#         "name": "Book",
#         "price": 500,
#         "category": "Education",
#         "description": "Python Programming",
#         "image": "https://via.placeholder.com/200",
#         "stock": 50
#     },
#     {
#         "id": 10,
#         "name": "Tablet",
#         "price": 18000,
#         "category": "Electronics",
#         "description": "Android Tablet",
#         "image": "https://via.placeholder.com/200",
#         "stock": 8
#     }
# ]

# @app.get("/products")
# def get_products():
#     return products



from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

# Allow React frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

products = [
    {
        "id": 1,
        "name": "Laptop",
        "price": 55000,
        "category": "Electronics",
        "description": "High performance laptop",
        "image": "https://via.placeholder.com/200",
        "stock": 10
    },
    {
        "id": 2,
        "name": "Mobile",
        "price": 25000,
        "category": "Electronics",
        "description": "Latest smartphone",
        "image": "https://via.placeholder.com/200",
        "stock": 15
    },
    {
        "id": 3,
        "name": "Headphones",
        "price": 2000,
        "category": "Accessories",
        "description": "Wireless headphones",
        "image": "https://via.placeholder.com/200",
        "stock": 25
    },
    {
        "id": 4,
        "name": "Keyboard",
        "price": 1500,
        "category": "Accessories",
        "description": "Mechanical keyboard",
        "image": "https://via.placeholder.com/200",
        "stock": 20
    },
    {
        "id": 5,
        "name": "Mouse",
        "price": 800,
        "category": "Accessories",
        "description": "Gaming mouse",
        "image": "https://via.placeholder.com/200",
        "stock": 30
    },
    {
        "id": 6,
        "name": "Watch",
        "price": 3000,
        "category": "Fashion",
        "description": "Smart watch",
        "image": "https://via.placeholder.com/200",
        "stock": 12
    },
    {
        "id": 7,
        "name": "Shoes",
        "price": 2500,
        "category": "Fashion",
        "description": "Running shoes",
        "image": "https://via.placeholder.com/200",
        "stock": 18
    },
    {
        "id": 8,
        "name": "Bag",
        "price": 1200,
        "category": "Fashion",
        "description": "Travel backpack",
        "image": "https://via.placeholder.com/200",
        "stock": 22
    },
    {
        "id": 9,
        "name": "Book",
        "price": 500,
        "category": "Education",
        "description": "Python Programming",
        "image": "https://via.placeholder.com/200",
        "stock": 50
    },
    {
        "id": 10,
        "name": "Tablet",
        "price": 18000,
        "category": "Electronics",
        "description": "Android Tablet",
        "image": "https://via.placeholder.com/200",
        "stock": 8
    }
]

@app.get("/products")
def get_products():
    return products