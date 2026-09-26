from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated
from rest_framework.exceptions import ValidationError
from .models import Category,Product,Order
from .serializers import CategorySerializer,ProductSerializer,OrderSerializer


class CategoryViewSet(viewsets.ModelViewSet):

    queryset = Category.objects.all()

    serializer_class = CategorySerializer


class ProductViewSet(viewsets.ModelViewSet):

    queryset = Product.objects.all()

    serializer_class = ProductSerializer

    def get_queryset(self):

        products = Product.objects.all()
        search = self.request.query_params.get("search")

        if search:
            products = products.filter(
                name__icontains=search
            )
        category = self.request.query_params.get("category")

        if category:
            products = products.filter(
                category_id=category
            )
        min_price = self.request.query_params.get("min_price")

        if min_price:
            products = products.filter(
                price__gte=min_price
            )
        max_price = self.request.query_params.get("max_price")

        if max_price:
            products = products.filter(
                price__lte=max_price
            )

        ordering = self.request.query_params.get("ordering")

        if ordering == "price":

            products = products.order_by("price")

        elif ordering == "-price":

            products = products.order_by("-price")

        else:

            products = products.order_by("-created_date")

        return products


class OrderViewSet(viewsets.ModelViewSet):

    queryset = Order.objects.all()

    serializer_class = OrderSerializer

    permission_classes = [IsAuthenticated]

    def get_queryset(self):

        return Order.objects.filter(
            user=self.request.user
        ).order_by("-order_date")

    def perform_create(self, serializer):

        product = serializer.validated_data["product"]

        quantity = serializer.validated_data["quantity"]
        if quantity > product.stock:

            raise ValidationError(
                "Not enough stock available."
            )

        total_price = product.price * quantity
        product.stock = product.stock - quantity

        product.save()
        serializer.save(
            user=self.request.user,
            total_price=total_price
        )