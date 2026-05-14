from selenium.webdriver.common.by import By
from pages.base_page import BasePage
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from utils.send_email_report import send_report


class ShoppingCartPage(BasePage):
    """
    Page Object Model for Shopping Cart Page
    Contains all locators and methods for shopping cart interactions
    """

    # Locators
    CART_PAGE_HEADER = (By.CSS_SELECTOR, "h1.cart-header")
    CART_ICON = (By.ID, "cart-icon")
    CART_ITEMS_CONTAINER = (By.CSS_SELECTOR, "div.cart-items")
    PRODUCT_ROW = (By.CSS_SELECTOR, "div.product-row")
    PRODUCT_NAME = (By.CSS_SELECTOR, "span.product-name")
    PRODUCT_UNIT_PRICE = (By.CSS_SELECTOR, "span.unit-price")
    PRODUCT_QUANTITY_INPUT = (By.CSS_SELECTOR, "input.quantity-input")
    PRODUCT_SUBTOTAL = (By.CSS_SELECTOR, "span.subtotal")
    DELETE_BUTTON = (By.CSS_SELECTOR, "button.delete-btn")
    CART_TOTAL = (By.ID, "cart-total")
    EMPTY_CART_MESSAGE = (By.CSS_SELECTOR, "div.empty-cart-message")
    RETURN_TO_CATALOG_BUTTON = (By.ID, "return-to-catalog-btn")
    LOADING_SPINNER = (By.CSS_SELECTOR, "div.loading-spinner")
    CLEAR_CART_BUTTON = (By.ID, "clear-cart-btn")

    def __init__(self, driver):
        """Initialize ShoppingCartPage with driver"""
        super().__init__(driver)
        self.url = "/cart"

    def open(self):
        """Navigate to shopping cart page"""
        try:
            self.driver.get(f"{self.base_url}{self.url}")
        except Exception as e:
            send_report(f"Failed to open shopping cart page: {str(e)}")
            raise

    def navigate_to_cart(self):
        """Click on cart icon to navigate to cart page"""
        try:
            self.click_element(self.CART_ICON)
        except Exception as e:
            send_report(f"Failed to navigate to cart: {str(e)}")
            raise

    def is_cart_page_displayed(self):
        """Check if cart page is displayed"""
        try:
            return self.is_element_visible(self.CART_PAGE_HEADER)
        except Exception as e:
            send_report(f"Failed to check if cart page is displayed: {str(e)}")
            return False

    def get_product_row(self, product_name):
        """Get product row element by product name"""
        try:
            product_rows = self.driver.find_elements(*self.PRODUCT_ROW)
            for row in product_rows:
                name_element = row.find_element(*self.PRODUCT_NAME)
                if name_element.text == product_name:
                    return row
            return None
        except Exception as e:
            send_report(f"Failed to get product row for {product_name}: {str(e)}")
            return None

    def get_product_details(self, product_name):
        """Get product details including name, unit price, quantity, and subtotal"""
        try:
            product_row = self.get_product_row(product_name)
            if not product_row:
                raise ValueError(f"Product {product_name} not found in cart")
            
            name = product_row.find_element(*self.PRODUCT_NAME).text
            unit_price = product_row.find_element(*self.PRODUCT_UNIT_PRICE).text
            quantity_input = product_row.find_element(*self.PRODUCT_QUANTITY_INPUT)
            quantity = int(quantity_input.get_attribute('value'))
            subtotal = product_row.find_element(*self.PRODUCT_SUBTOTAL).text
            
            return {
                'name': name,
                'unit_price': unit_price,
                'quantity': quantity,
                'subtotal': subtotal
            }
        except Exception as e:
            send_report(f"Failed to get product details for {product_name}: {str(e)}")
            raise

    def get_cart_total(self):
        """Get the overall cart total"""
        try:
            total_element = self.find_element(self.CART_TOTAL)
            return total_element.text
        except Exception as e:
            send_report(f"Failed to get cart total: {str(e)}")
            raise

    def is_product_in_cart(self, product_name):
        """Check if a product is present in the cart"""
        try:
            product_row = self.get_product_row(product_name)
            return product_row is not None
        except Exception as e:
            send_report(f"Failed to check if product {product_name} is in cart: {str(e)}")
            return False

    def update_product_quantity(self, product_name, new_quantity):
        """Update the quantity of a product in the cart"""
        try:
            product_row = self.get_product_row(product_name)
            if not product_row:
                raise ValueError(f"Product {product_name} not found in cart")
            
            quantity_input = product_row.find_element(*self.PRODUCT_QUANTITY_INPUT)
            quantity_input.clear()
            quantity_input.send_keys(str(new_quantity))
            
            # Wait for subtotal to update
            WebDriverWait(self.driver, 10).until(
                lambda driver: self.get_product_details(product_name)['quantity'] == new_quantity
            )
        except Exception as e:
            send_report(f"Failed to update quantity for {product_name}: {str(e)}")
            raise

    def delete_product(self, product_name):
        """Delete a product from the cart"""
        try:
            product_row = self.get_product_row(product_name)
            if not product_row:
                raise ValueError(f"Product {product_name} not found in cart")
            
            delete_button = product_row.find_element(*self.DELETE_BUTTON)
            delete_button.click()
            
            # Wait for product to be removed
            WebDriverWait(self.driver, 10).until(
                lambda driver: not self.is_product_in_cart(product_name)
            )
        except Exception as e:
            send_report(f"Failed to delete product {product_name}: {str(e)}")
            raise

    def get_product_count(self):
        """Get the number of products in the cart"""
        try:
            product_rows = self.driver.find_elements(*self.PRODUCT_ROW)
            return len(product_rows)
        except Exception as e:
            send_report(f"Failed to get product count: {str(e)}")
            return 0

    def is_empty_cart_message_displayed(self):
        """Check if empty cart message is displayed"""
        try:
            return self.is_element_visible(self.EMPTY_CART_MESSAGE)
        except Exception as e:
            send_report(f"Failed to check empty cart message: {str(e)}")
            return False

    def get_empty_cart_message(self):
        """Get the empty cart message text"""
        try:
            message_element = self.find_element(self.EMPTY_CART_MESSAGE)
            return message_element.text
        except Exception as e:
            send_report(f"Failed to get empty cart message: {str(e)}")
            raise

    def is_return_to_catalog_button_displayed(self):
        """Check if return to catalog button is displayed"""
        try:
            return self.is_element_visible(self.RETURN_TO_CATALOG_BUTTON)
        except Exception as e:
            send_report(f"Failed to check return to catalog button: {str(e)}")
            return False

    def are_product_line_items_visible(self):
        """Check if any product line items are visible"""
        try:
            product_rows = self.driver.find_elements(*self.PRODUCT_ROW)
            return len(product_rows) > 0
        except Exception as e:
            send_report(f"Failed to check product line items visibility: {str(e)}")
            return False

    def is_loading_spinner_visible(self):
        """Check if loading spinner is visible"""
        try:
            return self.is_element_visible(self.LOADING_SPINNER, timeout=2)
        except Exception:
            return False

    def is_page_refreshed(self):
        """Check if page was refreshed by verifying stale element"""
        try:
            # Store reference to an element
            cart_header = self.find_element(self.CART_PAGE_HEADER)
            # Try to access the element again
            cart_header.is_displayed()
            return False
        except Exception:
            return True

    def clear_cart(self):
        """Clear all items from the cart"""
        try:
            if self.is_element_visible(self.CLEAR_CART_BUTTON, timeout=2):
                self.click_element(self.CLEAR_CART_BUTTON)
            else:
                # Delete products one by one if clear button is not available
                product_rows = self.driver.find_elements(*self.PRODUCT_ROW)
                for row in product_rows:
                    delete_button = row.find_element(*self.DELETE_BUTTON)
                    delete_button.click()
                    WebDriverWait(self.driver, 5).until(
                        EC.staleness_of(row)
                    )
        except Exception as e:
            send_report(f"Failed to clear cart: {str(e)}")
            raise