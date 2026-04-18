from django.shortcuts import render
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework import status
from .models import Category

# Create your views here.


class add_category(APIView):

    def post(self,request):
        try:
            name=request.data.get('name')

            if not name:
                return Response({
                    'status':status.HTTP_400_BAD_REQUEST,
                    "message":"Name is required"
                },
                status=400
                )
            
            data = Category.objects.create(name=name)

            return Response({
                "status": 201,
                "message": "Category created successfully",
                "data": {
                    "id": data.id,
                    "name": data.name
                }
            })
        except Exception as e:
            print(e)
            return Response({
                'status':status.HTTP_500_INTERNAL_SERVER_ERROR,
                "message": "Internal Server Error"
            })
        
class get_categories(APIView):

    def get(self, request):
        try:
            data = Category.objects.all()

            result = []

            for i in data:
                result.append({
                    "id":i.id,
                    "name":i.name
                })

            return Response({
                "status":200,
                "data":result
            })
        
        except Exception as e:
            print("-->>",e)
            return Response({
                "status": 500,
                "message": "Internal Server Error"
            })


class get_single_category(APIView):

    def get(self, request):
        try:

            id=request.query_params.get('id')

            data = Category.objects.get(id=id)

            return Response({
                "status": 200,
                "data": {
                    "id": data.id,
                    "name": data.name
                }
            })
        
        except Category.DoesNotExist:
            return Response({
                "status": 404,
                "message": "Category not found"
            })
        

class update_category(APIView):

    def put(self, request):
        try:

            id=request.query_params.get('id')

            data = Category.objects.get(id=id)

            name = request.data.get('name')
            if name:
                data.name = name

            data.save()

            return Response({
                "status": 200,
                "message": "Category updated successfully",
                "data": {
                    "id": data.id,
                    "name":data.name
                }
            })

        except Category.DoesNotExist:
            return Response({
                "status": 404,
                "message": "Category not found"
            })
        
class delete_category(APIView):

    def delete(self, request):
        try:

            id=request.query_params.get('id')

            data = Category.objects.get(id=id)
            data.delete()

            return Response({
                "status": 200,
                "message": "Category deleted successfully"
            })

        except Category.DoesNotExist:
            return Response({
                "status": 404,
                "message": "Category not found"
            })