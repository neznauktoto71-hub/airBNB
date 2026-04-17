from .serializers import (UserProfileSerializers, CountrySerializers, CitySerializers, AmenitySerializers,
                          BookingPropertySerializers, PropertyListSerializers,
                          ReviewSerializers, PropertyDetailSerializers)

from .models import (UserProfile, Country, City, Property, Amenity,
                    Review, BookingProperty)
from rest_framework.filters import SearchFilter, OrderingFilter
from django_filters.rest_framework import DjangoFilterBackend
from .filters import PropertyFilter
from .permission import CheckOwner, CheckRole

from rest_framework import viewsets, generics, permissions

class UserProfileViewSet(viewsets.ModelViewSet):
    queryset = UserProfile.objects.all()
    serializer_class = UserProfileSerializers
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]

class CountryViewSet(viewsets.ModelViewSet):
    queryset = Country.objects.all()
    serializer_class = CountrySerializers
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    search_fields = ['country_name']
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]

class CityViewSet(viewsets.ModelViewSet):
    queryset = City.objects.all()
    serializer_class = CitySerializers
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    search_fields = ['city_name']
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]

class PropertyListViewSet(generics.ListCreateAPIView):
    queryset = Property.objects.all()
    serializer_class = PropertyListSerializers
    filter_backends = [DjangoFilterBackend, SearchFilter]
    search_fields = ['property_name']
    ordering_fields = ['price']
    filterset_class = PropertyFilter
    permission_classes = [permissions.IsAuthenticatedOrReadOnly, CheckRole]

class PropertyDetailViewSet(generics.RetrieveUpdateDestroyAPIView):
    queryset = Property.objects.all()
    serializer_class = PropertyDetailSerializers
    permission_classes = [permissions.IsAuthenticatedOrReadOnly, CheckOwner]

class AmenityViewSet(viewsets.ModelViewSet):
    queryset = Amenity.objects.all()
    serializer_class = AmenitySerializers
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]

class ReviewViewSet(viewsets.ModelViewSet):
    queryset = Review.objects.all()
    serializer_class = ReviewSerializers
    permission_classes = [permissions.IsAuthenticatedOrReadOnly, CheckRole]

class BookingPropertyViewSet(viewsets.ModelViewSet):
    queryset = BookingProperty.objects.all()
    serializer_class = BookingPropertySerializers
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]

