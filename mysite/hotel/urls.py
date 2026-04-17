from .views import (UserProfileViewSet, PropertyListViewSet, CountryViewSet,
                    CityViewSet, ReviewViewSet, BookingPropertyViewSet, AmenityViewSet, PropertyDetailViewSet)
from rest_framework import routers
from django.urls import path, include

router = routers.DefaultRouter()

router.register(r'user_profile', UserProfileViewSet, basename='user-profile')
router.register(r'country', CountryViewSet, basename='country')
router.register(r'amenity', AmenityViewSet, basename='amenity')
router.register(r'city', CityViewSet, basename='city')
router.register(r'review', ReviewViewSet, basename='review')
router.register(r'booking_property', BookingPropertyViewSet, basename='booking-property')

urlpatterns = [
    path('', include(router.urls)),
    path('property/', PropertyListViewSet.as_view(), name='property-list'),
    path('property/<int:pk>/', PropertyDetailViewSet.as_view(), name='property-detail'),
]
