import re
from playwright.sync_api import Page, expect

def test_has_title(page: Page):
    page.goto("https://blankfactor.com/", timeout=5000)
    #
    page.locator("li.industries-mega-menu-wrap").hover()
    # Wait for 1 second while the mouse remains over the element
    page.wait_for_timeout(1000) # Time in milliseconds
    page.get_by_role("link", name="Retirement and wealth").click()

    ##page.get_by_role("link", name="Retirement and wealth")##.scroll_into_view_if_needed()
    ##page.get_by_test_id("scrolling-container").hover()

    page.get_by_role("heading", name="Powering innovation in").scroll_into_view_if_needed()

    page.locator("*.flip-card").nth(2).hover(trial=True)
    # Wait for 1 second while the mouse remains over the element
    page.wait_for_timeout(1000) # Time in milliseconds

    expect(page.locator("*.flip-card .card-back").nth(2)).to_contain_text(
        "Automate your operations and get to market quickly and securely. " \
        "Leverage predictive data analytics using machine learning to build reliable," \
        " yet forward-thinking financial solutions.")
    

    page.get_by_role("link", name="Let's get started").scroll_into_view_if_needed()
    page.get_by_role("link", name="Let's get started").click()

    expect(page.locator("h1")).to_contain_text("Let’s talk")
    expect(page).to_have_url('https://blankfactor.com/contact/')
    title = page.title()
    expect(page).to_have_title('Contact | Blankfactor')
    print(title)

## Navigate to “http://blankfactor.com”. Accept our policy.
        ##2. Navigate to Industries and open the Retirement and Wealth section
        ##3. Scroll down until the section “Powering innovation in retirement services” and
        ##copy the text from the 3rd tile in the section (AI & Machine learning) by hovering it
        ##with the mouse.
        ##4. Scroll to the bottom of the page and click on the "Let's get started" button.
        ##5. Once the page is loaded, verify the page URL and the title.
        ##6. Print the text from the title.
        ###
        ##https://blankfactor.com/contact/