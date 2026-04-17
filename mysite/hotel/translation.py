from .models import Country, City, Amenity
from modeltranslation.translator import TranslationOptions,register

@register(Country)
class Country(TranslationOptions):
    fields = ('country_name',)

@register(City)
class City(TranslationOptions):
    fields = ('city',)

@register(Amenity)
class Amenity(TranslationOptions):
    fields = ('amenity_name',)