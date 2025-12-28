from django.shortcuts import render
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework import status
from rest_framework.exceptions import NotFound
from .serializers import OpenshopSerializers
from .models import Product

class OpenShop(APIView):
    def post(self, request):
        form = OpenshopSerializers(data=request.data, context={'request': request})
        if form.is_valid(raise_exception=True):
            form.save()
            return Response(form.data, status=status.HTTP_201_CREATED)
        return Response(form.errors, status=status.HTTP_400_BAD_REQUEST)
    
    def get(self, request):
        name = request.query_params.get('name')
        location = request.query_params.get('location')

        products = Product.objects.all()

        if name:
            products = products.filter(name__icontains=name)
        if location:
            products = products.filter(location__icontains=location)

        
        serializer = OpenshopSerializers(products, many=True, context={'request': request})
        return Response({
            "products": serializer.data
        }, status=status.HTTP_200_OK)

class OpenshopDetail(APIView):
    def get_object(self, pk):
        try:
            return Product.objects.get(pk=pk)
        except Product.DoesNotExist:
           raise NotFound(detail="Not found")
    
    def get(self, request, pk):
        product = self.get_object(pk)
        serializer = OpenshopSerializers(product)
        return Response(serializer.data, status=status.HTTP_200_OK)
    
    def put(self, request, pk):
        form = self.get_object(pk)
        serializer = OpenshopSerializers(form, data=request.data, context={'request': request})
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)
        return Response(serializer.error, status=status.HTTP_400_BAD_REQUEST)
    
    def delete(self, request, pk):
        product = self.get_object(pk)
        product.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)