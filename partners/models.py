from __future__ import annotations

from datetime import datetime

from django.core.validators import MinValueValidator
from django.db import models
from django.db.models import Sum


class MaterialType(models.Model):
    id = models.IntegerField("ID", primary_key=True, db_column="ID")
    material_type = models.CharField("Тип материала", max_length=255, unique=True, db_column="Material_Type")
    marriage_percent = models.DecimalField(
        "Процент брака",
        max_digits=5,
        decimal_places=2,
        validators=[MinValueValidator(0)],
        db_column="Marriage_Percent",
    )

    class Meta:
        verbose_name = "Тип материала"
        verbose_name_plural = "Типы материалов"
        ordering = ("material_type",)
        managed = False
        db_table = '"Material_type"'

    def __str__(self) -> str:
        return self.material_type


class ProductType(models.Model):
    id = models.IntegerField("ID", primary_key=True, db_column="ID")
    product_type = models.CharField("Тип продукции", max_length=255, unique=True, db_column="Product_type")
    ratio_product = models.DecimalField(
        "Коэффициент материала",
        max_digits=8,
        decimal_places=2,
        validators=[MinValueValidator(0)],
        db_column="Ratio_product",
    )

    class Meta:
        verbose_name = "Тип продукции"
        verbose_name_plural = "Типы продукции"
        ordering = ("product_type",)
        managed = False
        db_table = '"Product_type"'

    def __str__(self) -> str:
        return self.product_type


class Partner(models.Model):
    partner_type = models.CharField("Тип партнёра", max_length=255)
    partner_name = models.CharField("Наименование партнёра", max_length=255)
    director = models.CharField("ФИО директора", max_length=255)
    email = models.EmailField("Email", max_length=254)
    telephone_number = models.CharField("Телефон", max_length=32)
    legal_address = models.CharField("Юридический адрес", max_length=500)
    inn = models.BigIntegerField("ИНН", unique=True)
    rating = models.PositiveIntegerField("Рейтинг", default=0)

    class Meta:
        verbose_name = "Партнёр"
        verbose_name_plural = "Партнёры"
        ordering = ("partner_name",)
        managed = False
        db_table = "partners"

    def __str__(self) -> str:
        return self.partner_name

    @property
    def total_sales(self) -> int:
        value = PartnerProduct.objects.filter(brand_name=self.partner_name).aggregate(
            total=Sum("product_value")
        )["total"]
        return int(value or 0)

    @property
    def discount_percent(self) -> int:
        total_sales = self.total_sales
        if total_sales > 300_000:
            return 15
        if total_sales >= 50_000:
            return 10
        if total_sales >= 10_000:
            return 5
        return 0


class Product(models.Model):
    id = models.IntegerField("ID", primary_key=True, db_column="ID")
    product_type = models.ForeignKey(
        ProductType,
        verbose_name="Тип продукции",
        on_delete=models.PROTECT,
        related_name="products",
        db_column="Product_type_id",
    )
    product_type_name = models.CharField("Тип продукции (текст)", max_length=255, db_column="Product_type")
    product_name = models.CharField("Наименование продукции", max_length=255, db_column="Product_name")
    article = models.PositiveIntegerField("Артикул", unique=True, db_column="Articul")
    minimum_cost_partner = models.DecimalField(
        "Минимальная стоимость для партнёра",
        max_digits=10,
        decimal_places=2,
        validators=[MinValueValidator(0)],
        db_column="Minimum_cost_partner",
    )

    class Meta:
        verbose_name = "Продукция"
        verbose_name_plural = "Продукция"
        ordering = ("product_name",)
        managed = False
        db_table = '"Products"'

    def __str__(self) -> str:
        return self.product_name


class PartnerProduct(models.Model):
    id = models.IntegerField("ID", primary_key=True, db_column="ID")
    product = models.ForeignKey(
        Product,
        verbose_name="Продукция",
        on_delete=models.PROTECT,
        related_name="partner_products",
        db_column="product_id",
    )
    production = models.CharField("Наименование продукции", max_length=255, blank=True, db_column="Production")
    brand_name = models.CharField("Партнёр", max_length=255, blank=True, db_column="Brand_name")
    product_value = models.PositiveIntegerField("Количество", validators=[MinValueValidator(0)])
    sale_date = models.CharField("Дата продажи", max_length=32, db_column="Sale_date")

    class Meta:
        verbose_name = "История реализации"
        verbose_name_plural = "История реализации"
        ordering = ("-id",)
        managed = False
        db_table = '"Partner_products"'

    def __str__(self) -> str:
        return f"{self.brand_name} - {self.product}"

    @property
    def partner_name(self) -> str:
        return self.brand_name

    @property
    def sale_date_display(self) -> str:
        try:
            return datetime.strptime(self.sale_date, "%d.%m.%Y").strftime("%d.%m.%Y")
        except ValueError:
            return self.sale_date
