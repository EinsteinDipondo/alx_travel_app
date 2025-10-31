from rest_framework import serializers
from .models import Listing

class ListingSerializer(serializers.ModelSerializer):
    host_name = serializers.CharField(source='host.username', read_only=True)
    
    class Meta:
        model = Listing
        fields = [
            'id', 'title', 'description', 'price_per_night', 'property_type',
            'bedrooms', 'bathrooms', 'max_guests', 'address', 'city', 'country',
            'host', 'host_name', 'is_available', 'created_at', 'updated_at'
        ]
        read_only_fields = ['host', 'created_at', 'updated_at']