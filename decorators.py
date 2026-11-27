from ..utils.exceptions import InvalidDataError, MaximumAdoptionReachedError
from ..utils.validators import Validator


class Adopter:
    MAX_ADOPTIONS = 9

    def __init__(self, name, phone, national_id):
        self.name = Validator.validate_text(name, "Name")
        self.phone = Validator.validate_text(phone, "Phone")
        self.national_id = Validator.validate_text(national_id, "National ID")

        if not Validator.validate_phone(self.phone):
            raise InvalidDataError("Invalid mobile number. Use 11 digits, starting with 09.")
        if not Validator.validate_national_id(self.national_id):
            raise InvalidDataError("Invalid national ID format. It must contain 10 digits.")

        self.adopted_animals = []

    def add_animal(self, animal):
        if len(self.adopted_animals) >= self.MAX_ADOPTIONS:
            raise MaximumAdoptionReachedError(
                f"An adopter can adopt at most {self.MAX_ADOPTIONS} animals."
            )
        if animal not in self.adopted_animals:
            self.adopted_animals.append(animal)

    def remove_animal(self, animal):
        if animal in self.adopted_animals:
            self.adopted_animals.remove(animal)
