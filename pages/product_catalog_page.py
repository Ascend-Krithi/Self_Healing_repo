from selenium.webdriver.common.by import By
from pages.base_page import BasePage
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from utils.send_email_report import send_report


class ProductCatalogPage(BasePage):
    """
    Page Object Model for Product Catalog Page
    Contains all locators and methods for product catalog interactions
    """

    # Locators
    CATALOG_HEADER = (By.CSS_SELECTOR, "h1.catalog-header")
    PRODUCT_CARD = (By.CSS_SELECTOR, "div.product-card")
    PRODUCT_NAME = (By.CSS_SELECTOR, "h3.product-name")
    PRODUCT_PRICE = (By.CSS_SELECTOR, "span.product-price")
    ADD_TO_CART_BUTTON = (By.CSS_SELECTOR, "button.add-to-cart")
    QUANTITY_INPUT = (By.CSS_SELECTOR, "input.quantity-input")
    CART_ICON = (By.ID, "cart-icon")
    CART_BADGE = (By.CSS_SELECTOR, "span.cart-badge")

    def __init__(self, driver):
        """Initialize ProductCatalogPage with driver"""
        super().__init__(driver)
        self.url = "/catalog"

    def open(self):
        """Navigate to product catalog page"""
        try:
            self.driver.get(f"{self.base_url}{self.url}")
        except Exception as e:
            send_report(f"Failed to open product catalog page: {str(e)}")
            raise

    def is_catalog_page_displayed(self):
        """Check if catalog page is displayed"""
        try:
            return self.is_element_visible(self.CATALOG_HEADER)
        except Exception as e:
            send_report(f"Failed to check if catalog page is displayed: {str(e)}")
            return False

    def get_product_card(self, product_name):
        """Get product card element by product name"""
        try:
            product_cards = self.driver.find_elements(*self.PRODUCT_CARD)
            for card in product_cards:
                name_element = card.find_element(*self.PRODUCT_NAME)
                if name_element.text == product_name:
                    return card
            return None
        except Exception as e:
            send_report(f"Failed to get product card for {product_name}: {str(e)}")
            return None

    def add_product_to_cart(self, product_name, quantity=1):
        """Add a product to cart with specified quantity"""
        try:
            product_card = self.get_product_card(product_name)
            if not product_card:
                raise ValueError(f"Product {product_name} not found in catalog")
            
            # Set quantity if input field exists
            try:
                quantity_input = product_card.find_element(*self.QUANTITY_INPUT)
                quantity_input.clear()
                quantity_input.send_keys(str(quantity))
            except Exception:
                # If quantity input doesn't exist, click add to cart multiple times
                pass
            
            # Click add to cart button
            add_button = product_card.find_element(*self.ADD_TO_CART_BUTTON)
            
            if quantity > 1 and not self._has_quantity_input(product_card):
                # Click multiple times if no quantity input
                for _ in range(quantity):
                    add_button.click()
                    WebDriverWait(self.driver, 2).until(
                        lambda driver: True
                    )
            else:
                add_button.click()
            
            # Wait for cart to update
            WebDriverWait(self.driver, 10).until(
                lambda driver: self._is_cart_updated()
            )
        except Exception as e:
            send_report(f"Failed to add product {product_name} to cart: {str(e)}")
            raise

    def _has_quantity_input(self, product_card):
        """Check if product card has quantity input field"""
        try:
            product_card.find_element(*self.QUANTITY_INPUT)
            return True
        except Exception:
            return False

    def _is_cart_updated(self):
        """Check if cart badge is updated"""
        try:
            cart_badge = self.driver.find_element(*self.CART_BADGE)
            badge_count = int(cart_badge.text)
            return badge_count > 0
        except Exception:
            return True

    def get_product_price(self, product_name):
        """Get the price of a product"""
        try:
            product_card = self.get_product_card(product_name)
            if not product_card:
                raise ValueError(f"Product {product_name} not found in catalog")
            
            price_element = product_card.find_element(*self.PRODUCT_PRICE)
            return price_element.text
        except Exception as e:
            send_report(f"Failed to get price for {product_name}: {str(e)}")
            raise

    def is_product_available(self, product_name):
        """Check if a product is available in the catalog"""
        try:
            product_card = self.get_product_card(product_name)
            return product_card is not None
        except Exception as e:
            send_report(f"Failed to check availability of {product_name}: {str(e)}")
            return False