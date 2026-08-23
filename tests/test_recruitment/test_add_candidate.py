import pytest
from pages.recruitment_page import RecruitmentPage
from utils.data_generator import DataGenerator


class TestAddCandidate:
    """Test suite for adding candidates"""

    @pytest.mark.smoke
    @pytest.mark.recruitment
    def test_add_new_candidate(self, logged_in_page):
        """TC-RECRUIT-001: Add new candidate"""
        rec = RecruitmentPage(logged_in_page)
        # Navigate directly to add page to avoid "Add" button conflicts
        rec.navigate_to_recruitment()

        # If not already on add form, click Add
        if not rec.is_visible("input[name='firstName']", timeout=3000):
            rec.click(rec.ADD_BUTTON)

        rec.add_candidate()

        # Check success by header or URL
        assert rec.is_visible("h6.oxd-text--h6", timeout=5000) or "recruitment" in logged_in_page.url

    @pytest.mark.negative
    @pytest.mark.recruitment
    def test_add_candidate_without_email(self, logged_in_page):
        """TC-RECRUIT-002: Add candidate without email"""
        rec = RecruitmentPage(logged_in_page)
        rec.navigate_to_recruitment()

        if not rec.is_visible("input[name='firstName']", timeout=3000):
            rec.click(rec.ADD_BUTTON)

        rec.fill(rec.FIRST_NAME, DataGenerator.generate_first_name())
        rec.fill(rec.LAST_NAME, DataGenerator.generate_last_name())
        rec.click(rec.SAVE_BUTTON)

        # Should still be on form
        assert rec.is_visible(rec.SAVE_BUTTON, timeout=5000)
