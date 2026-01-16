# -*- coding: utf-8 -*-


import sys
from PyQt5.QtWidgets import (
    QApplication, QWidget, QVBoxLayout, QHBoxLayout, QFormLayout,
    QGroupBox, QLabel, QLineEdit, QPushButton, QTextEdit, QMessageBox
)
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QFont

from typing import Any


CART : dict = dict()

SPECIAL_OFFER_ITEMS = ["coffee", "apple", "cereal", "cheese", "pasta"]

COUPON_CODES: dict = {"WELCOME10": 0.10, "SAVE20": 0.20, "MEGA25": 0.25}

USED_COUPONS = set()


def add_item_to_cart(item_name : str, quantity: int, unit_price: float) -> None:
    """
    Add an item to the shopping cart.
    """
    if quantity <= 0 or unit_price <= 0:
        return

    else:
        # If item is new, add it to the cart
        if item_name not in CART.keys():
            CART[item_name] = [quantity, unit_price]

        # If item exists, update the quantity (old price remains)
        elif item_name in CART.keys():
            old_quantity = CART[item_name][0]
            old_unit_price = CART[item_name][1]
            new_quantity = old_quantity + quantity
            CART[item_name] = [new_quantity, old_unit_price]


def remove_item_from_cart(item_name: str, quantity: int) -> None:
    """
    Remove an item from the shopping cart.
    """
    if quantity <= 0:
        return
    else:
        if item_name not in CART.keys():
            return

        elif item_name in CART.keys():
            old_quantity = CART[item_name][0]
            old_unit_price = CART[item_name][1]
            new_quantity = old_quantity - quantity

            # Remove item if the quantity is not positive
            if new_quantity <= 0:
                CART.pop(item_name)

            # Update the quantity if items remain
            elif new_quantity > 0:
                CART[item_name] = [new_quantity, old_unit_price]


def display_cart() -> str:
    """
    Display the contents of the shopping cart.
    """
    if len(CART) == 0:
        return "Your cart is empty."

    else:
        the_string = ""
        for key, values in CART.items():
            if key not in SPECIAL_OFFER_ITEMS:
                the_string += f"\nItem: {key} | Quantity: {values[0]} | Unit price: {values[1]:.2f}"

            # Mark special offer items with an asterisk (*)
            elif key in SPECIAL_OFFER_ITEMS:
                the_string += f"\nItem: {key} * | Quantity: {values[0]} | Unit price: {values[1]:.2f}"

        return the_string


def get_cart_summary() -> str:
    """
    Get a summary of the shopping cart.
    """
    total_items = len(CART)

    total_quantity = 0
    for key, values in CART.items():
        total_quantity += values[0]

    total_before_discount = 0
    for key, values in CART.items():
        total_before_discount += values[0] * values[1]

    # Count how many unique items in the cart are 'Special Offer' items
    special_offer_items_list = set()
    for key, values in CART.items():
        if key in SPECIAL_OFFER_ITEMS:
            special_offer_items_list.add(key)
    special_offer_items = len(special_offer_items_list)

    the_string = f"\nTotal Items: {total_items}\nTotal Quantity: {total_quantity}\nTotal Price Before Discount: {total_before_discount:.2f}\nSpecial Offer Items: {special_offer_items}"
    return the_string


def calculate_total_price(coupon_code: str) -> float:
    """
    Calculates the final total cost of the cart, applying all discounts.
    """
    total_without_coupon = 0
    for key, values in CART.items():
        bulk_discount = 0
        special_offer_discount = 0

        if values[0] > 3:
            bulk_discount = 0.10

        if key in SPECIAL_OFFER_ITEMS:
            special_offer_discount = 0.05

        # Calculate total discount
        total_discount_rate = bulk_discount + special_offer_discount
        item_total = (values[0] * values[1]) * (1 - total_discount_rate)
        total_without_coupon += item_total

    # Apply coupon discount if valid and not used before
    if coupon_code in COUPON_CODES.keys() and coupon_code not in USED_COUPONS:
        total = total_without_coupon * ( 1 - COUPON_CODES[coupon_code])
        USED_COUPONS.add(coupon_code)

    else:
        total = total_without_coupon

    return float(f"{total:.2f}")



class ShoppingCartWindow(QWidget):
    """
    You do NOT need to modify this class.
    It uses the functions you implement above to interact with the cart.
    """

    def __init__(self):
        super().__init__()
        self.setWindowTitle('Smart Shopping Cart System')
        self.setGeometry(600, 200, 600, 500)
        self.initUI()
        self.applystyles()

    def applystyles(self):
        self.setStyleSheet("""
            QWidget {
                background-color: #f7f9fc;
                font-family: Arial, sans-serif;
                font-size: 14px;
            }
            QGroupBox {
                background-color: #ffffff;
                border: 1px solid #dbe3eb;
                border-radius: 8px;
                margin-top: 10px;
                padding: 10px;
            }
            QGroupBox::title {
                subcontrol-origin: margin;
                subcontrol-position: top left;
                padding: 5px 10px;
                background-color: #eaf1f8;
                border-radius: 5px;
                color: #2c3e50;
                font-weight: bold;
            }
            QLabel {
                color: #34495e;
            }
            QLineEdit {
                border: 1px solid #bdc3c7;
                padding: 8px;
                border-radius: 5px;
                background-color: #ffffff;
            }
            QTextEdit {
                border: 1px solid #bdc3c7;
                border-radius: 5px;
                background-color: #ffffff;
                color: #2c3e50;
            }
            QPushButton {
                background-color: #3498db;
                color: white;
                font-weight: bold;
                border: none;
                padding: 10px 15px;
                border-radius: 5px;
            }
            QPushButton:hover {
                background-color: #2980b9;
            }
            #StatusLabel {
                color: #7f8c8d;
                font-style: italic;
            }
        """)
    
    def initUI(self):
        # main layout
        self.main_layout = QVBoxLayout()
        self.main_layout.setSpacing(15)
        self.main_layout.setContentsMargins(15, 15, 15, 15)

        # --- Title ---
        self.title_label = QLabel("Welcome to the Smart Cart")
        self.title_label.setFont(QFont("Arial", 20, QFont.Bold))
        self.title_label.setAlignment(Qt.AlignCenter)
        self.main_layout.addWidget(self.title_label)

        # --- Item Management Group ---
        self.item_group = QGroupBox("Manage Items")
        self.item_layout = QFormLayout()
        
        self.item_name_input = QLineEdit()
        self.item_name_input.setPlaceholderText("e.g., apple")
        self.item_layout.addRow("Item Name:", self.item_name_input)
        
        self.quantity_input = QLineEdit()
        self.quantity_input.setPlaceholderText("e.g., 2")
        self.item_layout.addRow("Quantity:", self.quantity_input)

        self.unit_price_input = QLineEdit()
        self.unit_price_input.setPlaceholderText("e.g., 10.0")
        self.item_layout.addRow("Unit Price:", self.unit_price_input)
        
        self.button_layout = QHBoxLayout()
        self.add_button = QPushButton("Add to Cart")
        self.add_button.clicked.connect(self.handle_add_item)
        self.remove_button = QPushButton("Remove from Cart")
        self.remove_button.clicked.connect(self.handle_remove_item)
        self.remove_button.setStyleSheet("QPushButton { background-color: #e74c3c; } QPushButton:hover { background-color: #c0392b; }")

        self.button_layout.addWidget(self.add_button)
        self.button_layout.addWidget(self.remove_button)
        
        self.item_layout.addRow(self.button_layout)
        self.item_group.setLayout(self.item_layout)
        self.main_layout.addWidget(self.item_group)


        # --- Cart Display and Summary Group ---
        self.cart_group = QGroupBox("Shopping Cart")
        self.cart_layout = QVBoxLayout()

        display_btn = QPushButton("Display Cart Contents")
        self.cart_text = QTextEdit()
        self.cart_text.setReadOnly(True)
        
        display_btn.clicked.connect(self.handle_display_cart)
        display_btn.setStyleSheet("QPushButton { background-color: #9b59b6; } QPushButton:hover { background-color: #8e44ad; }")
        
        self.cart_layout.addWidget(display_btn)
        self.cart_layout.addWidget(self.cart_text)

        summary_btn = QPushButton("Show Cart Summary")
        self.summary_text = QTextEdit()
        self.summary_text.setReadOnly(True)
        summary_btn.clicked.connect(self.handle_summary)
        summary_btn.setStyleSheet("QPushButton { background-color: #f39c12; } QPushButton:hover { background-color: #e67e22; }")

        self.cart_layout.addWidget(summary_btn)
        self.cart_layout.addWidget(self.summary_text)
        
        
        self.cart_group.setLayout(self.cart_layout)
        self.main_layout.addWidget(self.cart_group)

        # --- Total Price Calculation Group ---
        self.total_group = QGroupBox("Calculate Total Price")
        self.total_layout = QVBoxLayout()

        self.coupon_layout = QHBoxLayout()
        self.coupon_input = QLineEdit()
        self.coupon_input.setPlaceholderText("Enter coupon code (e.g., WELCOME10)")
        self.calculate_total_button = QPushButton("Calculate Total")
        self.calculate_total_button.clicked.connect(lambda: self.handle_calculate_total(self.coupon_input.text().strip()))
        self.calculate_total_button.setStyleSheet("QPushButton { background-color: #27ae60; } QPushButton:hover { background-color: #229954; }")

        self.total_display = QLabel("Click 'Calculate Total' to see your summary.")
        self.total_display.setAlignment(Qt.AlignLeft)
        self.total_display.setWordWrap(True)
        self.total_layout.addWidget(self.total_display)

        self.coupon_layout.addWidget(self.coupon_input)
        self.coupon_layout.addWidget(self.calculate_total_button)
        self.total_layout.addLayout(self.coupon_layout)
        self.total_group.setLayout(self.total_layout)
        self.main_layout.addWidget(self.total_group)


        # Set main layout
        self.setLayout(self.main_layout)

    def handle_add_item(self) -> None:
        item_name = self.item_name_input.text().strip().lower()
        quantity = self.quantity_input.text().strip()
        unit_price = self.unit_price_input.text().strip()
        
        for k, v in {"Item Name": item_name, "Quantity": quantity, "Unit Price": unit_price}.items():
            if not v:
                QMessageBox.warning(self, "Input Error", f"{k} cannot be empty.")
                return
        
        if not self.is_int(quantity):
            QMessageBox.warning(self, "Input Error", "Quantity must be a integer.")
            return
        
        if not self.is_float(unit_price):
            QMessageBox.warning(self, "Input Error", "Unit Price must be a number.")
            return
        

        quantity = int(quantity)
        unit_price = float(unit_price)

        add_item_to_cart(item_name, quantity, unit_price)

        # clear text fields
        self.item_name_input.clear()
        self.quantity_input.clear()
        self.unit_price_input.clear()

    
    def handle_remove_item(self) -> None:
        item_name = self.item_name_input.text().strip().lower()
        quantity = self.quantity_input.text().strip()

        for k, v in {"Item Name": item_name, "Quantity": quantity}.items():
            if not v:
                QMessageBox.warning(self, "Input Error", f"{k} cannot be empty.")
                return
        
        if not self.is_int(quantity):
            QMessageBox.warning(self, "Input Error", "Quantity must be a integer.")
            return

        quantity = int(quantity)
        remove_item_from_cart(item_name, quantity)

        # clear text fields
        self.item_name_input.clear()
        self.quantity_input.clear()
        self.unit_price_input.clear()

    
    def handle_display_cart(self) -> None:
        cart_contents = display_cart()
        self.cart_text.setPlainText(cart_contents)

    def handle_summary(self) -> None:
        summary = get_cart_summary()
        self.summary_text.setPlainText(summary)

    def handle_calculate_total(self, coupon_code: str) -> None:
        total_price = calculate_total_price(coupon_code)
        self.total_display.clear()
        self.total_display.setText(f"Total Price: {total_price:.2f}")
        
    
    def is_float(self, value: Any) -> bool:
        if value is None:
            return False
        try:
            float(value)
            return True
        except ValueError:
            return False
    
    def is_int(self, value: Any) -> bool:
        if value is None:
            return False
        try:
            int(value)
            return True
        except ValueError:
            return False
               


if __name__ == '__main__':
    app = QApplication(sys.argv)
    window = ShoppingCartWindow()
    window.show()
    sys.exit(app.exec_())