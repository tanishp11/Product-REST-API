from django.urls import path
from category.views import add_category,get_categories,update_category,delete_category,get_single_category


urlpatterns = [

    # category
    path('category/add', add_category.as_view()),
    path('category/list', get_categories.as_view()),
    path('category/single', get_single_category.as_view()),
    path('category/update/', update_category.as_view()),
    path('category/delete/', delete_category.as_view()),
]