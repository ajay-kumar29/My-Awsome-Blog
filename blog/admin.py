from django.contrib import admin
from blog.models import blogModel,commentModel

# Register your models here.

admin.site.register((blogModel,commentModel))   #You have to use tuple format to register multiple models

