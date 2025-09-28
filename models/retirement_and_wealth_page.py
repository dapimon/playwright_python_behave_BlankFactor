from playwright.async_api import Page , expect

class RetirementAndWealthPage(Page):
    def __init__(self, page: Page):
        super().__init__(page)
        self.page = page
        self.powering_innovation_in_retirement_services = page.get_by_role("heading", name="Powering innovation in")
        self.lets_get_started_button = page.get_by_role("link", name="Let's get started")
        self.flip_card = page.locator("*.flip-card")

        self.card3_text = "Automate your operations and get to market quickly and securely. " \
        "Leverage predictive data analytics using machine learning to build reliable," \
        " yet forward-thinking financial solutions."

    async def verify_tird_card_content(self):
        await self.powering_innovation_in_retirement_services.scroll_into_view_if_needed()
        await self.flip_card.nth(2).hover(trial=True)
        # Wait for 1 second while the mouse remains over the element
        await self.page.wait_for_timeout(1000)
        cardtext = self.flip_card.nth(2).text_content()
        expect(self.flip_card.nth(2)).to_contain_text(self.card3_text)

    async def navigate_to_contact_page(self):
        await self.lets_get_started_button.scroll_into_view_if_needed()
        await self.lets_get_started_button.click()
