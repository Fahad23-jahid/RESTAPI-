from rest_framework import serializers
from .models import Category
from .models import Product
from .models import Order

class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields ="__all__"
class ProductSerializer(serializers.ModelSerializer):
    class Meta:
        model = Product
        fields = "__all__"

class OrderSerializer(serializers.ModelSerializer):

    user = serializers.ReadOnlyField(
        source="user.username"
    )

    total_price = serializers.ReadOnlyField()
    class Meta:
        model = Order
        fields ="__all__"
        read_only_fields = [
            "user",
            "total_price",
            "order_date",
        ]
