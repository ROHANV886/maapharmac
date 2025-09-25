from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import CustomUser,Product

admin.site.register(CustomUser, UserAdmin)

@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ('name', 'price', 'image')   # admin list columns
    search_fields = ('name',)                   # search box
    list_filter = ('price',)                    # filter by price