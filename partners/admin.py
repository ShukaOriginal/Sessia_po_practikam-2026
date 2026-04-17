from django.contrib import admin

from partners.models import MaterialType, Partner, PartnerProduct, Product, ProductType


@admin.register(Partner)
class PartnerAdmin(admin.ModelAdmin):
    list_display = ("partner_name", "partner_type", "director", "telephone_number", "rating")
    search_fields = ("partner_name", "director", "telephone_number", "email", "inn")
    list_filter = ("partner_type", "rating")


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ("product_name", "product_type", "article", "minimum_cost_partner")
    search_fields = ("product_name", "article")
    list_filter = ("product_type",)


@admin.register(PartnerProduct)
class PartnerProductAdmin(admin.ModelAdmin):
    list_display = ("brand_name", "product", "product_value", "sale_date")
    search_fields = ("brand_name", "product__product_name", "production")
    list_filter = ("sale_date",)


@admin.register(ProductType)
class ProductTypeAdmin(admin.ModelAdmin):
    list_display = ("product_type", "ratio_product")


@admin.register(MaterialType)
class MaterialTypeAdmin(admin.ModelAdmin):
    list_display = ("material_type", "marriage_percent")
