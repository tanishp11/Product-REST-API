from django.shortcuts import render
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .models import Product,Category


class add_product(APIView):
    def post(self,request):

        try:
            category_id = request.query_params.get('category_id')

            name=request.data.get('name')
            price=request.data.get('price')
            description=request.data.get('description')

            if not name or not  price or not description:
                return Response({
                    'status':status.HTTP_400_BAD_REQUEST,
                    'message':"Please enter required filed"
                })
            
            try:
                category= Category.objects.get(id=category_id)
            except Category.DoesNotExist:
                return Response({
                    "status": 404,
                    "message": "Category not found"
                })
            
            data = Product.objects.create(
                name=name,
                description=description,
                price=price,
                category=category
            )

            return Response({
                "status": status.HTTP_201_CREATED,
                "message":"Product created successfully",
                "data":{
                    "id":data.id,
                    "name": data.name,
                    "price": data.price,
                    "category":data.category.name,
                    "created_at":data.created_at
                }
            })
        except Exception as e:
            print("---EXP--->",e)
            return Response({
                'status':status.HTTP_500_INTERNAL_SERVER_ERROR,
                'message':"Something went wrong please try again"
                
            })


class get_products(APIView):

    def get(self,request):
        try:
            
            data=Product.objects.all()

            result = []

            for i in data:
                result.append({
                    "id": i.id,
                    "name":i.name,
                    "description":i.description,
                    "price":i.price,
                    "category":i.category.name
                })

            return Response({
                "status":status.HTTP_200_OK,
                "data":result
            })

        except Exception as e:
            print("---Exp--->",e)
            return Response({
                'status':status.HTTP_500_INTERNAL_SERVER_ERROR,
                'message':"Something went wrong please try again"
            
            })
        

class update_products(APIView):

    def put(self,request):

        try:
            category_id=request.query_params.get('category_id')
            product_id=request.query_params.get('product_id')

            if not product_id:
                return Response({
                    "status": 400,
                    "message": "product id is required"
                })
            
            try:
                product = Product.objects.get(id=product_id)
            except Product.DoesNotExist:
                return Response({
                    "status": 404,
                    "message": "Product not found"
                })
            
            name = request.data.get('name')
            price = request.data.get('price')
            description = request.data.get('description')

            if name:
                product.name = name

            if price:
                try:
                    product.price = float(price)
                except ValueError:
                    return Response({
                        "status": 400,
                        "message": "Price must be a number"
                    })

            if description:
                product.description = description

            product.save()

            return Response({
                "status":  status.HTTP_200_OK,
                "message": "Product updated successfully",
                "data": {
                    "id": product.id,
                    "name": product.name,
                    "price": product.price,
                    "category name": product.category.name
                }
            })

        except Exception as e:
            print("---Exp--->",e)
            return Response({
                    'status':status.HTTP_500_INTERNAL_SERVER_ERROR,
                    'message':"Something went wrong please try again"
                
                })


class delete_product(APIView):

    def post(self,request):
        try:

            product_id = request.query_params.get('product_id')

            if not product_id:
                return Response({
                    "status": 400,
                    "message": "products id is required"
                })

            # Fetch product safely
            try:
                product = Product.objects.get(id=product_id)
            except Product.DoesNotExist:
                return Response({
                    "status": 404,
                    "message": "Product not found"
                })

            product.delete()

            return Response({
                "status": 200,
                "message": "Product deleted successfully"
            })
        
        except Exception as e:
            print("---Exp--->", e)
            return Response({
                "status": 500,
                "message": "Something went wrong please try again"
            })