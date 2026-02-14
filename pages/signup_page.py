from playwright.sync_api import Page
from pages.base_page import BasePage


class SignupPage(BasePage):
    """
    Structure:
    1. LOCATORS - How to find elements
    2. __init__ - Constructor
    3. NAVIGATION - How to get to the page
    4. ACTIONS - What user can do
    5. GETTERS - Get information from page
    6. ASSERTIONS - Verify page state
    """

    # 1. store all selcetors as class variables
    SIGNUP_LINK = "a[href='/login']"
    SIGNUP_PATH = "a[href='/login']"
    USERNAME_INPUT = "input[data-qa = 'signup-name']"
    EMAIL_INPUT = "input[data-qa = 'signup-email']"
    SIGNUP_BUTTON = "button[data-qa='signup-button']"
    VERIFY_TITLE_TEXT = "(//h2[@class='title text-center' ] )[1]"
    GENDER_MALE_RADIO_BUTTON = "input[id='id_gender1']"
    GENDER_FEMALE_RADIO_BUTTON = "input[id='id_gender2']"
    PASSWORD_INPUT = "input[id='password']"
    DAY_SELECT = "select[data-qa='days']"
    MONTH_SELECT = "select[data-qa='months']"
    YEAR_SELECT = "select[data-qa='years']"
    NEWSLETTER_CHECKBOX = "input[name='newsletter']"
    OFFER_CHECKBOX = "input[name='optin']"
    FNAME_INPUT = "#first_name"
    LNAME_INPUT = "last_name"
    COMPANY_INPUT = "#company"
    ADDRESS_INPUT = "#address1"
    ADDRESS2_INPUT = "#address2"
    COUNTRY_SELECT = "#country"
    STATE_INPUT = "#state"
    CITY_INPUT = "#city"
    ZIPCODE_INPUT = "#zipcode"
    MOBILE_INPUT = "#mobile_number"
    CREATE_ACCOUNT_BUTTON = "button[data-qa='create-account']"

    def __init__(self, page: Page) -> None:
        super().__init__(page)

    # Navigation
    def open(self):
        from config.settings import settings

        self.navigate(settings.BASE_URL)

    # Action
    def signup_link(self) -> None:
        self.click(self.SIGNUP_LINK)
