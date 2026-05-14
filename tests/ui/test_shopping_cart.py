import pytest
from pages.shopping_cart_page import ShoppingCartPage
from pages.product_catalog_page import ProductCatalogPage
from core.driver_factory import get_driver
from utils.send_email_report import send_report


class TestShoppingCart:
    """Test suite for shopping cart functionality"""

    @pytest.fixture(autouse=True)
    def setup(self):
        """Setup method to initialize driver and page objects"""
        self.driver = get_driver()
        self.cart_page = ShoppingCartPage(self.driver)
        self.catalog_page = ProductCatalogPage(self.driver)
        yield
        self.driver.quit()

    def test_tc_004_verify_multiple_products_in_cart(self):
        """
        Test Case: TC-004
        Description: Verify multiple products are displayed correctly in cart with accurate details
        """
        try:
            # Step 2: Add Product A (qty: 1) and Product B (qty: 3) to the cart
            self.catalog_page.open()
            self.catalog_page.add_product_to_cart("Wireless Mouse", 1)
            self.catalog_page.add_product_to_cart("Coffee Subscription", 3)
            
            # Step 3: Navigate to the shopping cart page
            self.cart_page.navigate_to_cart()
            
            # Verify shopping cart page is displayed
            assert self.cart_page.is_cart_page_displayed(), "Shopping cart page is not displayed"
            
            # Step 4: Verify product details for Product A and Product B
            product_a_details = self.cart_page.get_product_details("Wireless Mouse")
            assert product_a_details['name'] == "Wireless Mouse", "Product A name mismatch"
            assert product_a_details['unit_price'] == "$25.00", "Product A unit price mismatch"
            assert product_a_details['quantity'] == 1, "Product A quantity mismatch"
            assert product_a_details['subtotal'] == "$25.00", "Product A subtotal mismatch"
            
            product_b_details = self.cart_page.get_product_details("Coffee Subscription")
            assert product_b_details['name'] == "Coffee Subscription", "Product B name mismatch"
            assert product_b_details['unit_price'] == "$15.99", "Product B unit price mismatch"
            assert product_b_details['quantity'] == 3, "Product B quantity mismatch"
            assert product_b_details['subtotal'] == "$47.97", "Product B subtotal mismatch"
            
            # Step 5: Check the overall cart total
            cart_total = self.cart_page.get_cart_total()
            assert cart_total == "$72.97", f"Expected cart total $72.97, but got {cart_total}"
            
        except Exception as e:
            send_report(f"TC-004 failed: {str(e)}")
            raise

    def test_tc_005_verify_quantity_update_without_page_refresh(self):
        """
        Test Case: TC-005
        Description: Verify quantity update reflects instantly without page refresh
        """
        try:
            # Step 2: Ensure Product A is in cart with quantity 1 and subtotal $25.00
            self.catalog_page.open()
            self.catalog_page.add_product_to_cart("Wireless Mouse", 1)
            self.cart_page.navigate_to_cart()
            
            # Verify Product A is present in cart
            assert self.cart_page.is_product_in_cart("Wireless Mouse"), "Product A is not present in cart"
            
            initial_details = self.cart_page.get_product_details("Wireless Mouse")
            assert initial_details['quantity'] == 1, "Initial quantity should be 1"
            assert initial_details['subtotal'] == "$25.00", "Initial subtotal should be $25.00"
            
            # Step 3: Change the quantity of Product A to 5
            self.cart_page.update_product_quantity("Wireless Mouse", 5)
            
            # Step 4: Observe the line item subtotal and cart total
            updated_details = self.cart_page.get_product_details("Wireless Mouse")
            assert updated_details['quantity'] == 5, "Quantity should be updated to 5"
            assert updated_details['subtotal'] == "$125.00", "Line item subtotal should be $125.00"
            
            cart_total = self.cart_page.get_cart_total()
            assert cart_total == "$125.00", f"Cart total should be $125.00, but got {cart_total}"
            
            # Step 5: Check for page refresh or loading spinner
            assert not self.cart_page.is_page_refreshed(), "Page should not refresh"
            assert not self.cart_page.is_loading_spinner_visible(), "Loading spinner should not be visible"
            
        except Exception as e:
            send_report(f"TC-005 failed: {str(e)}")
            raise

    def test_tc_007_verify_product_deletion_and_cart_recalculation(self):
        """
        Test Case: TC-007
        Description: Verify product deletion removes item and recalculates cart total
        """
        try:
            # Step 2: Ensure Product A (subtotal $25.00) and Product C (subtotal $89.99) are in cart
            self.catalog_page.open()
            self.catalog_page.add_product_to_cart("Wireless Mouse", 1)
            self.catalog_page.add_product_to_cart("Laptop Stand", 1)
            self.cart_page.navigate_to_cart()
            
            # Verify both products are present in cart
            assert self.cart_page.is_product_in_cart("Wireless Mouse"), "Product A is not present in cart"
            assert self.cart_page.is_product_in_cart("Laptop Stand"), "Product C is not present in cart"
            
            # Step 3: Click 'Delete' for Product C
            self.cart_page.delete_product("Laptop Stand")
            
            # Verify Product C is removed from the cart
            assert not self.cart_page.is_product_in_cart("Laptop Stand"), "Product C should be removed from cart"
            
            # Step 4: Check the cart total
            cart_total = self.cart_page.get_cart_total()
            assert cart_total == "$25.00", f"Cart total should be $25.00, but got {cart_total}"
            
            # Step 5: Verify only Product A remains in the cart
            assert self.cart_page.is_product_in_cart("Wireless Mouse"), "Product A should remain in cart"
            product_count = self.cart_page.get_product_count()
            assert product_count == 1, f"Only 1 product should remain, but found {product_count}"
            
        except Exception as e:
            send_report(f"TC-007 failed: {str(e)}")
            raise

    def test_tc_008_verify_empty_cart_message_and_navigation(self):
        """
        Test Case: TC-008
        Description: Verify empty cart displays appropriate message and return button
        """
        try:
            # Step 2: Ensure the shopping cart is empty
            self.cart_page.open()
            self.cart_page.clear_cart()
            
            # Verify no items are present in the cart
            product_count = self.cart_page.get_product_count()
            assert product_count == 0, "Cart should be empty"
            
            # Step 3: Navigate to the cart page
            self.cart_page.navigate_to_cart()
            
            # Step 4: Observe the cart page
            # Verify message 'Your cart is empty' is displayed
            assert self.cart_page.is_empty_cart_message_displayed(), "Empty cart message should be displayed"
            empty_message = self.cart_page.get_empty_cart_message()
            assert "Your cart is empty" in empty_message, f"Expected 'Your cart is empty', but got '{empty_message}'"
            
            # Verify 'Return to Product Catalog' button is displayed
            assert self.cart_page.is_return_to_catalog_button_displayed(), "Return to Product Catalog button should be displayed"
            
            # Verify no product line items are shown
            assert not self.cart_page.are_product_line_items_visible(), "No product line items should be visible"
            
        except Exception as e:
            send_report(f"TC-008 failed: {str(e)}")
            raise