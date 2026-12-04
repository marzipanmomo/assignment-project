from django.contrib import admin
from .models import Category, Product, ContactMessage, Order, OrderItem

# Register your models here.
@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('name', 'group', 'position', 'slug')
    list_editable = ('position',)
    list_filter = ('group',)
    prepopulated_fields = {'slug': ('name',)}

@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ('name', 'price', 'is_featured')
    list_filter = ('is_featured', 'categories__group')
    search_fields = ('name',)
    filter_horizontal = ('categories',)

admin.site.register(ContactMessage)

class OrderItemInLine(admin.TabularInline):
    model = OrderItem
    extra = 0
    can_delete = False
    readonly_fields = ('product', 'name', 'price', 'quantity')

@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ('id', 'full_name', 'email', 'total', 'status', 'created_at')
    list_filter = ('status', 'created_at')
    search_fields = ('full_name', 'email')
    readonly_fields = ('created_at',)
    inlines = [OrderItemInLine]