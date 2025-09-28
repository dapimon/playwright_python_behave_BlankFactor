from playwright.async_api import Page , expect

class HomePage(Page):
    def __init__(self, page: Page):
        super().__init__(page)
        self.page = page
        self.industries_menu = page.locator("li.industries-mega-menu-wrap")
        self.retirement_and_wealth_menu_option = page.get_by_role("link", name="Retirement and wealth")

    async def navigate_to_retirement_and_wealth(self):
        await self.page.goto("http://blankfactor.com", timeout=5000)
        await self.industries_menu.hover()
        # Wait for 1 second while the mouse remains over the element
        await self.page.wait_for_timeout(1000) # Time in milliseconds
        await self.retirement_and_wealth_menu_option.click()


        


