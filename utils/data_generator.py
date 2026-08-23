from faker import Faker
import random

fake = Faker()


class DataGenerator:
    @staticmethod
    def generate_first_name():
        return fake.first_name()

    @staticmethod
    def generate_last_name():
        return fake.last_name()

    @staticmethod
    def generate_email():
        return fake.email()

    @staticmethod
    def generate_employee_id():
        return str(random.randint(1000, 9999))

    @staticmethod
    def generate_username():
        return fake.user_name() + str(random.randint(10, 99))

    @staticmethod
    def generate_phone():
        return fake.phone_number()[:10]

    @staticmethod
    def generate_address():
        return fake.address()

    @staticmethod
    def generate_date():
        return fake.date_between(start_date="-1y", end_date="today").strftime("%Y-%m-%d")
