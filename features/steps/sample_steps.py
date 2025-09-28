from behave import given , when , then
from behave.api.async_step import async_run_until_complete

from models.contact_page import ContactPage
from models.home_page import HomePage
from models.retirement_and_wealth_page import RetirementAndWealthPage


@given('i go to the blankfactor page and Navigate to the Retirement and Wealth section')
@async_run_until_complete
async def open_login_url(context):
    login_page = HomePage(context.page)
    await login_page.navigate_to_retirement_and_wealth()

@when(u'i scroll down to hover the 3rd title card')
@async_run_until_complete
async def step_impl(context):
    RetirementAndWealth_page = RetirementAndWealthPage(context.page)
    await RetirementAndWealth_page.verify_tird_card_content()

@when(u'i navigate to the contact page')
@async_run_until_complete
async def step_impl(context):
    RetirementAndWealth_page = RetirementAndWealthPage(context.page)
    await RetirementAndWealth_page.navigate_to_contact_page()

@then(u'i should see i am in the contact page')
@async_run_until_complete
async def step_impl(context):
    contact_page = ContactPage(context.page)
    await contact_page.verify_current_page()