from django.urls import path
from product.views import *

urlpatterns = [

    path('product/add',add_product.as_view()),
    path('product/list',get_products.as_view()),
    path('product/update',update_products.as_view()),
    path('product/delete',delete_product.as_view())

]