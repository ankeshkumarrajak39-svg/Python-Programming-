import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

data = {
    'Order_ID': range(101, 121),

    'Customer': [
        'Aman', 'Riya', 'Karan', 'Neha', 'Rahul',
        'Priya', 'Ankit', 'Sneha', 'Rohit', 'Pooja',
        'Aman', 'Riya', 'Karan', 'Neha', 'Rahul',
        'Priya', 'Ankit', 'Sneha', 'Rohit', 'Pooja'
    ],

    'Product': [
        'Laptop', 'Mobile', 'Tablet', 'Laptop', 'Headphone',
        'Mobile', 'Laptop', 'Tablet', 'Mobile', 'Headphone',
        'Tablet', 'Laptop', 'Mobile', 'Headphone', 'Laptop',
        'Tablet', 'Mobile', 'Laptop', 'Headphone', 'Tablet'
    ],

    'Category': [
        'Electronics', 'Electronics', 'Electronics',
        'Electronics', 'Accessories', 'Electronics',
        'Electronics', 'Electronics', 'Electronics',
        'Accessories', 'Electronics', 'Electronics',
        'Electronics', 'Accessories', 'Electronics',
        'Electronics', 'Electronics', 'Electronics',
        'Accessories', 'Electronics'
    ],

    'Quantity': [
        2, 1, 3, 1, 4, 2, 1, 2, 3, 5,
        2, 1, 2, 3, 1, 4, 2, 1, 2, 3
    ],

    'Price': [
        50000, 20000, 15000, 55000, 2000,
        22000, 48000, 14000, 21000, 1500,
        16000, 52000, 23000, 2500, 51000,
        13000, 19000, 60000, 1800, 17000
    ],

    'Discount': [
        10, 5, 0, 15, 10, 5, 20, 10, 0, 5,
        15, 10, 5, 0, 10, 20, 5, 15, 10, 0
    ],

    'Rating': [
        4.5, 4.0, 3.5, 4.8, 4.2, 4.1, 3.8,
        4.6, 3.9, 4.3, 4.0, 4.7, 4.2, 3.8,
        4.9, 4.1, 4.4, 4.6, 4.0, 3.7
    ],

    'Payment_Mode': [
        'UPI', 'Card', 'Cash', 'UPI', 'Card',
        'UPI', 'Cash', 'Card', 'UPI', 'Cash',
        'Card', 'UPI', 'UPI', 'Cash', 'Card',
        'UPI', 'Card', 'Cash', 'UPI', 'Card'
    ],

    'Delivery_Days': [
        3, 5, 7, 4, 2, 6, 8, 3, 5, 2,
        4, 3, 6, 5, 4, 7, 3, 5, 2, 6
    ]
}

df = pd.DataFrame(data)
print(df)

