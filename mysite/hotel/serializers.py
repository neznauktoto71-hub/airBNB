from rest_framework import serializers

from .models import (UserProfile, Country, City, Amenity, Property,
                     Review, BookingProperty)

class UserProfileSerializers(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields = '__all__'

class CountrySerializers(serializers.ModelSerializer):
    class Meta:
        model = Country
        fields = ['country_name', 'country_image']

class CitySerializers(serializers.ModelSerializer):
    class Meta:
        model = City
        fields = ['city', 'city_image']

class AmenitySerializers(serializers.ModelSerializer):
    class Meta:
        model = Amenity
        fields = ['amenity_name', 'amenity_image']

class PropertyListSerializers(serializers.ModelSerializer):
    class Meta:
        model = Property
        fields = ['id', 'property_name', 'property_image']

class ReviewSerializers(serializers.ModelSerializer):
    class Meta:
        model = Review
        fields = '__all__'

class PropertyDetailSerializers(serializers.ModelSerializer):
    class Meta:
        model = Property
        fields = '__all__'


    def get_avg_rating(self, obj):
        return obj.get_avg_rating()

    def get_count_reviews(self, obj):
        return obj.get_avg_rating()


class BookingPropertySerializers(serializers.ModelSerializer):
    class Meta:
        model = BookingProperty
        fields = '__all__'