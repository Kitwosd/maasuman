from django.contrib import admin
from . models import Category, Product, Slider

class SliderAdmin(admin.ModelAdmin):
    model = Slider
    list_display =['id','image','order_number']
admin.site.register(Slider,SliderAdmin)


class CategoryAdmin(admin.ModelAdmin):
    model = Category
    list_display =['categories_name','image','order_number']
admin.site.register(Category, CategoryAdmin)

class ProductAdmin(admin.ModelAdmin):
    model = Product
    list_display  =['product_id','product_name','current_price','previous_price','wholesaler','ordering','short_discriptions']
admin.site.register(Product,ProductAdmin)