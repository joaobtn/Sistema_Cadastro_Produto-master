from django.contrib import admin

from .models import Brand, Category, Product

# Register your models here.

@admin.register(Brand)
class BrandAdmin(admin.ModelAdmin):
    list_display = (
        'name', 'is_active', 'description', 'created_at', 'update_at'
    )
    list_filter = ('is_active',)
    search_fields = ('name',)
    list_per_page = 10
