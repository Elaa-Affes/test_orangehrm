import subprocess
import sys
from pathlib import Path
from config.config import Config


class ReportGenerator:
    def __init__(self):
        self.config = Config()
        self.report_dir = Path(self.config.JENKINS_REPORT_DIR)
        self.report_dir.mkdir(parents=True, exist_ok=True)
        self.test_dirs = [
            "tests/test_login",
            "tests/test_pim",
            "tests/test_admin",
            "tests/test_leave",
            "tests/test_recruitment",
            "tests/test_dashboard"
        ]

    def generate_global_report(self):
        """Genere le rapport global de tous les tests"""
        cmd = [
            sys.executable, "-m", "pytest", "tests/",
            f"--html={self.report_dir}/report_global.html",
            "--self-contained-html",
            "-v", "--tb=short",
            "--numprocesses=4"
        ]
        subprocess.run(cmd)
        print(f"✅ Rapport global genere: {self.report_dir}/report_global.html")

    def generate_individual_reports(self):
        """Genere un rapport HTML par feature"""
        for test_dir in self.test_dirs:
            feature_name = Path(test_dir).name.replace("test_", "")
            report_path = self.report_dir / f"report_{feature_name}.html"

            cmd = [
                sys.executable, "-m", "pytest", test_dir,
                f"--html={report_path}",
                "--self-contained-html",
                "-v", "--tb=short"
            ]
            subprocess.run(cmd)
            print(f"✅ Rapport {feature_name} genere: {report_path}")

    def generate_all(self):
        """Pipeline complet: global + individuels"""
        self.generate_global_report()
        self.generate_individual_reports()


if __name__ == "__main__":
    generator = ReportGenerator()
    generator.generate_all()
