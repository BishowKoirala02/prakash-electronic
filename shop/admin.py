from django.contrib import admin
from .models import Category, Product, SiteContent


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ('name', 'category', 'brand', 'price', 'offer_price', 'published', 'demo')
    list_filter = ('category', 'published', 'featured', 'demo')
    search_fields = ('name', 'brand', 'model_number')
    list_editable = ('price', 'offer_price', 'published')


admin.site.register(Category)


@admin.register(SiteContent)
class ContentAdmin(admin.ModelAdmin):
    def has_add_permission(self, request):
        return super().has_add_permission(request) and not SiteContent.objects.exists()

    def has_delete_permission(self, request, obj=None):
        return False


admin.site.site_header = 'Prakash Electronic | Content Management'