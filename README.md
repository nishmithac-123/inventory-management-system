# Inventory Management System

## Introduction
The Inventory Management System is a Python-based application developed using Object-Oriented Programming concepts. It helps manage product details, stock quantities, and product records.

## Features
- Add new products.
- View available products.
- Remove products.
- Update stock quantities.
- Sell products.
- Save inventory data in JSON format.
- Save inventory data in CSV format.
- Load saved JSON and CSV data.
- Handle errors using custom exceptions.

## OOP Concepts Used
- **Encapsulation:** Private attributes and properties.
- **Inheritance:** ElectronicProduct and ClothingProduct inherit from Product.
- **Polymorphism:** Different product classes provide their own category and display methods.
- **Custom Exceptions:** Handles invalid products, duplicate IDs, missing products, and insufficient stock.

## Technologies Used
- Python
- Object-Oriented Programming
- JSON
- CSV
- Pytest
- Pytest-Cov

## Installation

Create and activate a virtual environment:

```bash
python -m venv .venv
.venv\Scripts\activate
```

Install the project:

```bash
python -m pip install -e .
```

## Run the Application

```bash
inventory-manager
```

## Run Unit Tests

```bash
python -m pytest -v
```

## Check Test Coverage

```bash
python -m pytest --cov=inventory --cov-report=term-missing
```

## Test Results

- Total tests: 24
- Passed: 24
- Failed: 0
- Code coverage: 85%

## Project Structure

```text
inventory_management_system/
│
├── src/
│   └── inventory/
│       ├── __init__.py
│       ├── exceptions.py
│       ├── product.py
│       ├── electronic_product.py
│       ├── clothing_product.py
│       ├── inventory_manager.py
│       ├── storage.py
│       └── main.py
│
├── tests/
│   ├── test_product.py
│   ├── test_inventory_manager.py
│   ├── test_storage.py
│   └── test_main.py
│
├── data/
├── reports/
├── pyproject.toml
└── README.md
```