from django.shortcuts import render
from.serializers import CategorySerializer,FoodSerializer
from.models import Category,Food
from rest_framework.response import Response
from rest_framework.decorators import api_view

@api_view(['POST'])
def  add_category(request):
    serializers=CategorySerializer(data=request.data)
    if serializers.is_valid():
        serializers.save()
        return Response("Category Added Successfully")
    return Response(serializers.errors)

@api_view(['GET'])
def all_category(request):
    category=Category.objects.all()
    serializers=CategorySerializer(category,many=True)
    return Response(serializers.data)


@api_view(['GET'])
def single_category(request,id):
    category=Category.objects.get(id=id)
    serializers=CategorySerializer(category,many=False)
    return Response(serializers.data)


@api_view(['PUT'])
def update_category(request,id):
    category=Category.objects.get(id=id)
    serializers=CategorySerializer(data=request.data,instance=category,partial=True)
    if serializers.is_valid():
        serializers.save()
        return Response("Category Updated Successfully")
    return Response(serializers.errors)

@api_view(['DELETE'])
def delete_category(request,id):
    category=Category.objects.get(id=id)
    category.delete()
    return Response("Category Deleted Successfully")


@api_view(['POST'])
def  add_food(request):
    serializers=FoodSerializer(data=request.data)
    if serializers.is_valid():
        serializers.save()
        return Response("Food Added Successfully")
    return Response(serializers.errors)


@api_view(['GET'])
def all_food(request):
    food=Food.objects.all()
    serializers=FoodSerializer(food,many=True)
    return Response(serializers.data)

@api_view(['GET'])
def single_food(request,id):
    food=Food.objects.get(id=id)
    serializers=FoodSerializer(food,many=False)
    return Response(serializers.data)

@api_view(['PUT'])
def update_food(request,id):
    food=FoodSerializer.objects.get(id=id)
    serializers=FoodSerializer(data=request.data,instance=food,partial=True)
    if serializers.is_valid():
        serializers.save()
        return Response("Food Updated Succeesfully")
    return Response(serializers.error)

@api_view(['DELETE'])
def delete_food(request,id):
    food=Food.objects.get(id=id)
    food.delete()
    return Response("Food Deleted Successfully")

