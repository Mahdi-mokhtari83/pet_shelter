import re


class Validator:
    PHONE_PATTERN = re.compile(r"^09\d{9}$")
    NATIONAL_ID_PATTERN = re.compile(r"^\d{10}$")

    @staticmethod
    def validate_phone(phone):
        return bool(Validator.PHONE_PATTERN.fullmatch(phone))

    @staticmethod
    def validate_national_id(national_id):
        return bool(Validator.NATIONAL_ID_PATTERN.fullmatch(national_id))

    @staticmethod
    def validate_text(value, field_name):
        if not isinstance(value, str) or not value.strip():
            raise ValueError(f"{field_name} cannot be empty.")
        return value.strip()

    @staticmethod
    def validate_age(age):
        if isinstance(age, bool) or not isinstance(age, int) or age < 0:
            raise ValueError("Age must be a non-negative integer.")
        return age
