from playwright.sync_api import Page, expect, Locator, TimeoutError
import time

class BasePage:

    def __init__(self, page: Page):
        self.page = page

    """Điều hướng tới URL được chỉ định."""
    def _open_url(self, url: str):
        print(f"[BasePage] Navigave to: {url}")
        self.page.goto(url, wait_until="domcontentloaded")

    def _get_locator(self, locator: str) -> Locator:
        """Trả về đối tượng Locator từ chuỗi selector."""
        return self.page.locator(locator)

    def _click(self, locator: str):
        """Thực hiện click với xử lý lỗi và ghi log."""
        try:
            self._get_locator(locator).click()
        except TimeoutError as e:
            print(f"Error: Can't click to {locator} due to {e}")
            raise

    def _fill(self, locator: str, text: str):
        """Điền dữ liệu vào ô input."""
        print(f"[Fill] '{text}' into { locator}")
        self._get_locator(locator).fill(text)

    def _assert_text_visible(self, locator: str, value: str):
        """Kiểm tra văn bản mong đợi hiển thị trên giao diện."""
        print(f"[Assert] Kiểm tra '{value}' hiển thị")
        expect(self._get_locator(locator)).to_contain_text(value)

    def _select_menu(self, text:str):
        Locator= "//li/a//span[normalize-space()={text}]"
        self._click(Locator)

    def _take_screenshot(self, filename: str):
        """Lưu ảnh chụp màn hình (sử dụng khi test fail)."""
        path = f"screenshots/{filename}_{int(time.time())}.png"
        self.page.screenshot(path=path)
        print(f"[SCREENSHOT] save as: {path}")
