from pages.base_page import BasePage
from utils.data_generator import DataGenerator


class RecruitmentPage(BasePage):
    ADD_BUTTON = "button:has-text('Add')"
    FIRST_NAME = "input[name='firstName']"
    LAST_NAME = "input[name='lastName']"
    EMAIL = "div.oxd-input-group:has(label:has-text('Email')) input"
    VACANCY_DROPDOWN = "(//div[contains(@class,'oxd-select-wrapper')])[1]"
    SAVE_BUTTON = "button[type='submit']"
    SUCCESS_TOAST = "div.oxd-toast--success"
    SHORTLIST_BUTTON = "button:has-text('Shortlist')"
    SCHEDULE_INTERVIEW_BUTTON = "button:has-text('Schedule Interview')"
    INTERVIEW_TITLE = "div.oxd-input-group:has(label:has-text('Interview Title')) input"
    INTERVIEWER = "input[placeholder*='Type for hints']"
    DATE = "div.oxd-input-group:has(label:has-text('Date')) input"
    MARK_PASSED_BUTTON = "button:has-text('Mark Interview Passed')"
    OFFER_JOB_BUTTON = "button:has-text('Offer Job')"
    HIRE_BUTTON = "button:has-text('Hire')"
    CONFIRM_BUTTON = "button:has-text('Save')"

    def navigate_to_recruitment(self):
        self.navigate_to(self.config.BASE_URL + "/recruitment/viewCandidates")
        return self

    def add_candidate(self, first_name: str = None, last_name: str = None, email: str = None):
        if not first_name:
            first_name = DataGenerator.generate_first_name()
        if not last_name:
            last_name = DataGenerator.generate_last_name()
        if not email:
            email = DataGenerator.generate_email()

        # Only click Add if we're on the list page (not already on add form)
        if self.is_visible(self.ADD_BUTTON, timeout=3000):
            self.click(self.ADD_BUTTON)
            self.page.wait_for_timeout(2000)

        self.fill(self.FIRST_NAME, first_name)
        self.fill(self.LAST_NAME, last_name)
        self.fill(self.EMAIL, email)

        # Select first vacancy
        if self.is_visible(self.VACANCY_DROPDOWN, timeout=3000):
            self.page.locator(self.VACANCY_DROPDOWN).click()
            self.page.wait_for_timeout(500)
            self.page.locator("div[role='option']").first.click()

        self.click(self.SAVE_BUTTON)
        self.page.wait_for_timeout(5000)
        self.logger.info(f"Candidate added: {first_name} {last_name}")
        return self

    def shortlist_candidate(self):
        self.click(self.SHORTLIST_BUTTON)
        self.click(self.CONFIRM_BUTTON)
        self.page.wait_for_timeout(3000)
        return self

    def schedule_interview(self, title: str, interviewer: str, date: str):
        self.click(self.SCHEDULE_INTERVIEW_BUTTON)
        self.page.wait_for_timeout(1000)
        self.fill(self.INTERVIEW_TITLE, title)
        self.page.locator(self.INTERVIEWER).first.fill(interviewer)
        self.page.wait_for_timeout(1500)
        self.page.keyboard.press("ArrowDown")
        self.page.keyboard.press("Enter")
        self.fill(self.DATE, date)
        self.click(self.SAVE_BUTTON)
        self.page.wait_for_timeout(5000)
        return self

    def mark_interview_passed(self):
        self.click(self.MARK_PASSED_BUTTON)
        self.click(self.CONFIRM_BUTTON)
        self.page.wait_for_timeout(3000)
        return self

    def offer_job(self):
        self.click(self.OFFER_JOB_BUTTON)
        self.click(self.CONFIRM_BUTTON)
        self.page.wait_for_timeout(3000)
        return self

    def hire_candidate(self):
        self.click(self.HIRE_BUTTON)
        self.click(self.CONFIRM_BUTTON)
        self.page.wait_for_timeout(3000)
        self.logger.info("Candidate hired successfully!")
        return self
