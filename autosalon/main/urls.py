from django.urls import path
from .views import brand_list, car_list


urlpatterns = [
    path('', brand_list, name="Brand"),
    path('car/', car_list, name="Car"),
]