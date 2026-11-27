from ..utils.validators import Validator


class Animal:
    _next_id = 1

    def __init__(self, name, age, gender, breed):
        self.id = Animal._next_id
        Animal._next_id += 1
        self.name = Validator.validate_text(name, "Name")
        self.age = Validator.validate_age(age)
        self.gender = Validator.validate_text(gender, "Gender")
        self.breed = Validator.validate_text(breed, "Breed")
        self._adopted = False

    @property
    def adopted(self):
        return self._adopted

    def show_info(self):
        status = "Adopted" if self.adopted else "Available"
        return (
            f"ID: {self.id} | Type: {self.__class__.__name__} | "
            f"Name: {self.name} | Age: {self.age} | Gender: {self.gender} | "
            f"Breed: {self.breed} | Status: {status}"
        )

    def make_sound(self):
        return "The animal makes a sound."

    def _set_adopted(self, value):
        self._adopted = value


class Dog(Animal):
    def make_sound(self):
        return "Woof!"


class Cat(Animal):
    def make_sound(self):
        return "Meow!"


class Bird(Animal):
    def make_sound(self):
        return "Tweet!"


class Rabbit(Animal):
    def make_sound(self):
        return "Squeak!"
