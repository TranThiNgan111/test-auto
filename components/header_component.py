from core.base_page import BasePage

class HeaderComponent(BasePage):
    """Đại diện cho thanh header hiển thị trên mọi trang."""

    header_items= [
        "//header//a[@data-original-title='Account Settings']",
        "//header//span[@data-original-title='Apps']",
        "//header//a[@data-original-title='System Calendar']",
        "//header//a[@data-original-title='System Reports']",
        "//header//div//li[1]//a[@data-toggle='dropdown']",
        "//header//a[@data-original-title='Todo List']",
        "//header//div//li[2]//a[@data-toggle='dropdown']",
        "//header//a[contains(@class, 'btn-outline-primary')]"
    ]

    def open_menu(self):
        """Mở menu điều hướng."""
        self._click(self.MENU_BUTTON, "Menu Button")

    def logout(self):
        """Đăng xuất khỏi hệ thống."""
        self.open_menu()
        self._click(self.LOGOUT_LINK, "Logout Link")

    def go_to_cart(self):
        """Chuyển sang trang giỏ hàng."""
        self._click(self.CART_ICON, "Cart Icon")
