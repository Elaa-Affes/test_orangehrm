import re
import pytest
from playwright.sync_api import Page, expect
from pages.time_page import TimePage
from faker import Faker

fake = Faker()


class TestProjectInfo:

    def test_add_new_customer(self, logged_in_page: Page):
        time_page = TimePage(logged_in_page)
        time_page.go_to_customers()

        customer_name = f"Customer {fake.company()}"
        time_page.add_customer(name=customer_name, description="Created by automation test")

        # Vérifier le toast de succès
        expect(time_page.success_toast).to_be_visible(timeout=5000)

    def test_view_projects_page(self, logged_in_page: Page):
        time_page = TimePage(logged_in_page)
        time_page.go_to_projects()

        expect(logged_in_page).to_have_url(re.compile(r".*viewProjects.*"))
        expect(time_page.btn_add).to_be_visible()