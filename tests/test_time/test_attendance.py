import re
import pytest
from playwright.sync_api import Page, expect
from pages.time_page import TimePage


class TestAttendance:

    def test_punch_in_and_out(self, logged_in_page: Page):
        time_page = TimePage(logged_in_page)
        time_page.go_to_punch_in_out()

        expect(logged_in_page).to_have_url(re.compile(r".*attendance.*"))

        punched_in = time_page.punch_in()
        if punched_in:
            assert time_page.is_success_displayed() or time_page.btn_punch_out.is_visible()
        else:
            assert time_page.btn_punch_out.is_visible()

        punched_out = time_page.punch_out()
        if punched_out:
            assert time_page.is_success_displayed() or time_page.btn_punch_in.is_visible()