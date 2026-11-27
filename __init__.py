from ..utils.decorators import log_operation
from ..utils.exceptions import (
    AnimalAlreadyAdoptedError,
    AnimalNotAdoptedError,
    AnimalNotFoundError,
    DuplicateAnimalError,
)
from ..services.storage import load_data, save_data


class Shelter:
    def __init__(self, name="Pet Shelter"):
        self.name = name
        self.animals = []
        self.adopters = {}
        load_data(self)

    def _save(self):
        save_data(self)

    def _find_animal(self, animal_id):
        for animal in self.animals:
            if animal.id == animal_id:
                return animal
        raise AnimalNotFoundError(f"No animal found with ID {animal_id}.")

    @log_operation
    def add_animal(self, animal):
        for existing in self.animals:
            if (existing.name.casefold() == animal.name.casefold()
                    and existing.__class__ is animal.__class__):
                raise DuplicateAnimalError(
                    f"A {animal.__class__.__name__.lower()} named '{animal.name}' already exists."
                )
        self.animals.append(animal)
        self._save()
        return animal

    @log_operation
    def remove_animal(self, animal_id):
        animal = self._find_animal(animal_id)
        if animal.adopted:
            raise AnimalAlreadyAdoptedError("Return the animal before removing it.")
        self.animals.remove(animal)
        self._save()
        return animal

    def search_by_name(self, name):
        search_term = name.strip().casefold()
        return [animal for animal in self.animals if search_term in animal.name.casefold()]

    def search_by_species(self, species):
        search_term = species.strip().casefold()
        return [
            animal for animal in self.animals
            if animal.__class__.__name__.casefold() == search_term
        ]

    def show_animals(self):
        return list(self.animals)

    @log_operation
    def adopt_animal(self, animal_id, adopter):
        animal = self._find_animal(animal_id)
        if animal.adopted:
            raise AnimalAlreadyAdoptedError("This animal has already been adopted.")

        saved_adopter = self.adopters.get(adopter.national_id)
        if saved_adopter is None:
            saved_adopter = adopter
            self.adopters[adopter.national_id] = saved_adopter

        saved_adopter.add_animal(animal)
        animal._set_adopted(True)
        self._save()
        return animal

    @log_operation
    def return_animal(self, animal_id):
        animal = self._find_animal(animal_id)
        if not animal.adopted:
            raise AnimalNotAdoptedError("This animal has not been adopted.")

        for adopter in self.adopters.values():
            if animal in adopter.adopted_animals:
                adopter.remove_animal(animal)
                break

        animal._set_adopted(False)
        self._save()
        return animal

    def show_available_animals(self):
        return [animal for animal in self.animals if not animal.adopted]

    def show_adopted_animals(self):
        return [animal for animal in self.animals if animal.adopted]
