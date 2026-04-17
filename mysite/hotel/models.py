from django.contrib.auth.models import AbstractUser
from django.db import models

from django.core.validators import MaxValueValidator, MinValueValidator
from phonenumber_field.modelfields import PhoneNumberField
from rest_framework.fields import CharField


class UserProfile(AbstractUser):
    age = models.PositiveSmallIntegerField(validators=[MinValueValidator(17),
                                                       MaxValueValidator(70)], default=18)
    phone_number = PhoneNumberField(region='KG', default='+996')
    profile_image = models.ImageField(upload_to='profile_images/', null=True, blank=True)
    USER_ROLE = (
    ('guest', 'guest'),
    ('host', 'host')
    )
    role = models.CharField(max_length=10, choices=USER_ROLE, default='guest')

class Country(models.Model):
    country_name = models.CharField(max_length=32)
    country_image = models.ImageField(upload_to='country_images/')

    def __str__(self):
        return self.country_name

class City(models.Model):
    city = models.CharField(max_length=32)
    city_image = models.ImageField(upload_to='city_images/')

class Amenity(models.Model):
    amenity_name = models.CharField(max_length=32)
    amenity_image = models.ImageField(upload_to='amenity_images/')

class Property(models.Model):
    country = models.ForeignKey(Country, on_delete=models.CASCADE, related_name='hotel_country')
    city = models.ForeignKey(City, on_delete=models.CASCADE, related_name='city_hotel')
    property_name = models.CharField(max_length=32)
    property_image = models.ImageField(upload_to='hotel_images/')
    address = models.CharField(max_length=60)
    amenity = models.ManyToManyField(Amenity)
    description = models.TextField()
    price = models.PositiveSmallIntegerField(default=0)


    def __str__(self):
        return f'{self.city}: {self.property_name}'

    def get_avg_rating(self):
        reviews = self.reviews.all()
        if reviews.exists():
            return sum([i.stars for i in reviews]) / reviews.count()
        return 0

    def get_count_reviews(self):
        reviews = self.reviews.all()
        if reviews.exists():
            return reviews.count()

class Review(models.Model):
    user = models.ForeignKey(UserProfile, on_delete=models.CASCADE)
    hotel = models.ForeignKey(Property, on_delete=models.CASCADE, related_name='reviews')
    comment = models.TextField(null=True, blank=True)
    stars = models.PositiveSmallIntegerField(choices=[(i, str(i))for i in range(1, 6)], null=True, blank=True)

class BookingProperty(models.Model):
    user = models.ForeignKey(UserProfile, on_delete=models.CASCADE)
    hotel = models.ForeignKey(Property, on_delete=models.CASCADE)
    check_in_date = models.DateField()
    check_out_date = models.DateField()
    grown_ups = models.PositiveSmallIntegerField(default=0)
    children = models.PositiveSmallIntegerField(default=0)

