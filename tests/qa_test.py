import re
from playwright.sync_api import Page, expect

class LoginPage:
    def __init__(self, page: Page):
        self.page = page
        self.username = page.locator("[data-test='username']")
        self.password = page.locator("[data-test='password']")
        self.login_btn = page.locator("[data-test='login-button']")

    def login(self, user, password):
        self.username.fill(user)
        self.password.fill(password)
        self.login_btn.click()

class InventoryPage:
    def __init__(self, page: Page):
        self.page = page
        self.backpack_add_btn = page.locator("[data-test='add-to-cart-sauce-labs-backpack']")
        self.light = page.locator("[data-test=\"add-to-cart-sauce-labs-bike-light\"]")
        self.onesie = page.locator("[data-test=\"add-to-cart-sauce-labs-onesie\"]")
        self.shirt_red = page.locator("[data-test=\"add-to-cart-test.allthethings()-t-shirt-(red)\"]")

        self.cart_link = page.locator("[data-test='shopping-cart-link']")

    def add_to_cart(self):
        self.backpack_add_btn.click()
        self.light.click()
        self.onesie.click()
        self.shirt_red.click()

    def go_to_cart(self):
        self.cart_link.click()

class CartPage:
    def __init__(self, page: Page):
        self.page = page
        self.checkout_btn = page.locator("[data-test='checkout']")

    def proceed_to_checkout(self):
        self.checkout_btn.click()

class CheckoutPage:
    def __init__(self, page: Page):
        self.page = page
        self.first_name = page.locator("[data-test='firstName']")
        self.last_name = page.locator("[data-test='lastName']")
        self.postal_code = page.locator("[data-test='postalCode']")
        self.continue_btn = page.locator("[data-test='continue']")
        self.finish_btn = page.locator("[data-test='finish']")
        self.complete_header = page.locator("[data-test='complete-header']")

    def fill_info(self, fname, lname, zip_code):
        self.first_name.fill(fname)
        self.last_name.fill(lname)
        self.postal_code.fill(zip_code)
        self.continue_btn.click()

    def finish_checkout(self):
        self.finish_btn.click()

def test(page: Page) -> None:
    login_page = LoginPage(page)
    inventory_page = InventoryPage(page)
    cart_page = CartPage(page)
    checkout_page = CheckoutPage(page)

    page.goto("https://www.saucedemo.com/")
    login_page.login("standard_user", "secret_sauce")
    
    expect(page).to_have_url(re.compile(".*inventory.html"))

    inventory_page.add_to_cart()
    inventory_page.go_to_cart()

    expect(page).to_have_url(re.compile(".*cart.html"))
    
    cart_page.proceed_to_checkout()
    
    checkout_page.fill_info("Matt", "Piolo", "4103")
    checkout_page.finish_checkout()

    expect(page).to_have_url(re.compile(".*checkout-complete.html"))

    expect(checkout_page.complete_header).to_contain_text("Thank you for your order!")