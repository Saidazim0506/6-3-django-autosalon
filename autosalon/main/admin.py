from django.contrib import admin
from django.utils.cache import has_vary_header

from .models import Brand, Car

# Register your models here.

admin.site.register(Brand)
admin.site.register(Car)
