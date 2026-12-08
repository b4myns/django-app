from django.contrib import admin


from .models import Category, Ingredient, Product

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('id_cat', 'cat_name')
    search_fields = ('cat_name',)

@admin.register(Ingredient)
class IngredientAdmin(admin.ModelAdmin):
    list_display = ('id_ing', 'ing_name')
    search_fields = ('ing_name',)

@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ('id_prd', 'prd_name', 'price', 'category', 'created_at')
    list_filter = ('category', 'created_at')
    search_fields = ('prd_name',)
    filter_horizontal = ('ingredients',)
