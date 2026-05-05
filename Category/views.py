from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .models import Category
from .serializers import CategorySerializer
from .permissions import IsAdminUserRole


class CategoryListAPIView(APIView):
    def get(self, request):
        categories = Category.objects.filter(parent_category=None)
        serializer = CategorySerializer(categories, many=True)
        return Response(serializer.data)


class CategoryCreateAPIView(APIView):
    permission_classes = [IsAdminUserRole]

    def post(self, request):
        serializer = CategorySerializer(data=request.data)

        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=201)

        return Response(serializer.errors, status=400)


class CategoryDetailAPIView(APIView):
    permission_classes = [IsAdminUserRole]

    def put(self, request, pk):
        try:
            category = Category.objects.get(pk=pk)
        except Category.DoesNotExist:
            return Response({"error": "Not Found"}, status=404)

        serializer = CategorySerializer(category, data=request.data)

        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)

        return Response(serializer.errors, status=400)

    def delete(self, request, pk):
        try:
            category = Category.objects.get(pk=pk)
        except Category.DoesNotExist:
            return Response({"error": "Not Found"}, status=404)

        category.delete()
        return Response({"message": "Deleted Successfully"})