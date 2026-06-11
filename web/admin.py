from django.contrib import admin
from web.models import Customers, Subscribers, Features, videoBlog, Testimonial, MarketingFeature, Product, Choices, Contact
# Register your models here.

class CustomersAdmin(admin.ModelAdmin):
    list_display = ["id", "image"]
admin.site.register(Customers, CustomersAdmin)

admin.site.register(Subscribers)


class FeaturesAdmin(admin.ModelAdmin):
    list_display = ["id", "title", "testimonial_author", "author_designation", "description"]
admin.site.register(Features, FeaturesAdmin)

class videoBlogAdmin(admin.ModelAdmin):
    list_display = ["id", "title"]

admin.site.register(videoBlog, videoBlogAdmin)

class TestimonialAdmin(admin.ModelAdmin):
    list_display = ["id", "name", "designation"]

admin.site.register(Testimonial, TestimonialAdmin)

class MarketingFeatureAdmin(admin.ModelAdmin):
    list_display = ["id", "title", "description"]

admin.site.register(MarketingFeature, MarketingFeatureAdmin)

class ProductAdmin(admin.ModelAdmin):
    list_display = ["id", "title", "description"]

admin.site.register(Product, ProductAdmin)

class ChoicesAdmin(admin.ModelAdmin):
    list_display = ["id", "title"]


admin.site.register(Choices, ChoicesAdmin)

admin.site.register(Contact)