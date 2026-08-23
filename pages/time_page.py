from playwright.sync_api import Page, expect
from utils.logger import get_logger

logger = get_logger("time_page")


class TimePage:
    def __init__(self, page: Page):
        self.page = page
        self.logger = logger
        self.base_url = "https://opensource-demo.orangehrmlive.com/web/index.php"

        # === MENU PRINCIPAL ===
        self.menu_time = self.page.locator('span:has-text("Time")').first

        # === TIMESHEETS ===
        self.my_timesheets_menu = self.page.locator('a:has-text("My Timesheets")').first
        self.employee_timesheets_menu = self.page.locator('a:has-text("Employee Timesheets")').first

        # === ATTENDANCE ===
        self.attendance_menu = self.page.locator('a:has-text("Attendance")').first
        self.punch_in_out_menu = self.page.locator('a:has-text("Punch In/Out")').first
        self.my_records_menu = self.page.locator('a:has-text("My Records")').first

        # Punch buttons - OrangeHRM uses specific button text
        self.btn_punch_in = self.page.locator('button:has-text(" In")').first
        self.btn_punch_out = self.page.locator('button:has-text(" Out")').first
        self.note_input = self.page.locator('textarea[placeholder*="Type here"]').first
        self.success_toast = self.page.locator('.oxd-toast--success')
        self.error_toast = self.page.locator('.oxd-toast--error')

        # === PROJECT INFO ===
        self.project_info_menu = self.page.locator('a:has-text("Project Info")').first
        self.customers_menu = self.page.locator('a:has-text("Customers")').first
        self.projects_menu = self.page.locator('a:has-text("Projects")').first

        # Formulaire Add
        self.btn_add = self.page.locator('button:has-text("Add")').first
        self.btn_save = self.page.locator('button:has-text("Save")').first

    # --- NAVIGATION DIRECTE PAR URL (plus fiable) ---
    def navigate_to_time(self):
        self.logger.info("Navigation vers le module Time")
        self.page.goto(f"{self.base_url}/time/viewTimeModule")
        self.page.wait_for_load_state("networkidle")

    def go_to_my_timesheet(self):
        self.logger.info("Ouverture de My Timesheets")
        self.navigate_to_time()
        self.page.goto(f"{self.base_url}/time/viewMyTimesheet")
        self.page.wait_for_load_state("networkidle")

    def go_to_punch_in_out(self):
        self.logger.info("Ouverture de Punch In/Out")
        self.navigate_to_time()
        self.page.goto(f"{self.base_url}/attendance/punchIn")
        self.page.wait_for_load_state("networkidle")

    def go_to_my_records(self):
        self.logger.info("Ouverture de My Records")
        # Navigation via UI (plus fiable que goto direct)
        self.navigate_to_time()
        # Cliquer sur Attendance dans le topbar menu
        self.page.get_by_role("listitem").filter(has_text="Attendance").click()
        self.page.wait_for_load_state("networkidle")
        # Cliquer sur My Records dans le sous-menu
        self.page.locator('a[href*="viewMyAttendanceList"]').click()
        self.page.wait_for_load_state("networkidle")

    def go_to_customers(self):
        self.logger.info("Ouverture de Customers")
        self.navigate_to_time()
        self.page.goto(f"{self.base_url}/time/viewCustomers")
        self.page.wait_for_load_state("networkidle")

    def go_to_projects(self):
        self.logger.info("Ouverture de Projects")
        self.navigate_to_time()
        self.page.goto(f"{self.base_url}/time/viewProjects")
        self.page.wait_for_load_state("networkidle")

    # --- ACTIONS ---
    def punch_in(self, note: str = "Test automation - Punch In"):
        self.logger.info("Tentative de Punch In")
        try:
            if self.btn_punch_in.is_visible(timeout=5000):
                if note:
                    self.note_input.fill(note)
                self.btn_punch_in.click()
                self.page.wait_for_load_state("networkidle")
                self.page.wait_for_timeout(1500)
                return True
        except Exception as e:
            self.logger.warning(f"Punch In non disponible: {e}")
        return False

    def punch_out(self, note: str = "Test automation - Punch Out"):
        self.logger.info("Tentative de Punch Out")
        try:
            if self.btn_punch_out.is_visible(timeout=5000):
                if note:
                    self.note_input.fill(note)
                self.btn_punch_out.click()
                self.page.wait_for_load_state("networkidle")
                self.page.wait_for_timeout(1500)
                return True
        except Exception as e:
            self.logger.warning(f"Punch Out non disponible: {e}")
        return False

    def add_customer(self, name: str, description: str = ""):
        self.logger.info(f"Ajout du client: {name}")
        self.btn_add.click()
        self.page.wait_for_timeout(1000)
        
        # Remplir le formulaire - chercher le premier input visible
        name_input = self.page.locator('.oxd-form input.oxd-input').first
        name_input.wait_for(state="visible", timeout=10000)
        name_input.fill(name)
        
        if description:
            desc_input = self.page.locator('.oxd-form textarea').first
            if desc_input.is_visible():
                desc_input.fill(description)
        
        self.btn_save.click()
        self.page.wait_for_load_state("networkidle")
        self.page.wait_for_timeout(1500)

    def is_success_displayed(self) -> bool:
        try:
            return self.success_toast.is_visible(timeout=3000)
        except:
            return False

    def get_attendance_records_count(self) -> int:
        try:
            return self.page.locator('.oxd-table-card').count()
        except:
            return 0