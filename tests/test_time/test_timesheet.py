import re
import pytest
from playwright.sync_api import Page, expect
from pages.time_page import TimePage


class TestTimesheet:

    def test_view_my_timesheet(self, logged_in_page: Page):
        time_page = TimePage(logged_in_page)
        time_page.go_to_my_timesheet()

        expect(logged_in_page).to_have_url(re.compile(r".*viewMyTimesheet.*"))
        # Vérifier le titre de la page (d'après le snapshot ARIA réel)
        expect(logged_in_page.get_by_role("heading", name="My Timesheet")).to_be_visible()
        # Vérifier aussi la période
        expect(logged_in_page.get_by_text("Timesheet Period")).to_be_visible()

    def test_edit_button_visible(self, logged_in_page: Page):
        time_page = TimePage(logged_in_page)
        time_page.go_to_my_timesheet()

        expect(logged_in_page.get_by_role("button", name="Edit")).to_be_visible()