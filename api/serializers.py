from rest_framework import serializers

from .models import Product


class ProductSerializer(serializers.ModelSerializer):
    class Meta:
        model = Product
        fields = ['id', 'name', 'price', 'created_at']
        read_only_fields = ['id', 'created_at']

    def validate_name(self, value):
        if value is None or len(value.strip()) < 2:
            raise serializers.ValidationError('Ensure this field has at least 2 characters.')
        return value

    def validate_price(self, value):
        if value is None:
            raise serializers.ValidationError('This field may not be null.')
        if value < 0:
            raise serializers.ValidationError('Ensure this value is greater than or equal to 0.')
        return value
