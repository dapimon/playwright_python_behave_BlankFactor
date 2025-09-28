from playwright.async_api import Page , expect

class ContactPage(Page):
    def __init__(self, page: Page):
        super().__init__(page)
        self.page = page
        self.expected_url = "https://blankfactor.com/contact/"
        self.expected_title = 'Contact | Blankfactor'

    async def verify_current_page(self):
        expect(self.page).to_have_url(self.expected_url)
        title = await self.page.title()
        expect(self.page).to_have_title(self.expected_title)
        print(title)


