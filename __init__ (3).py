class PetShelterError(Exception):
    """Base exception for the Pet Shelter application."""


class AnimalNotFoundError(PetShelterError):
    pass


class DuplicateAnimalError(PetShelterError):
    pass


class AnimalAlreadyAdoptedError(PetShelterError):
    pass


class AnimalNotAdoptedError(PetShelterError):
    pass


class MaximumAdoptionReachedError(PetShelterError):
    pass


class InvalidDataError(PetShelterError):
    pass
