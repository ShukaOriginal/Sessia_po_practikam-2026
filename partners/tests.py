from datetime import date
from decimal import Decimal

from django.test import TestCase

from partners.models import Partner, PartnerProduct, Product, ProductType
from partners.services import calculate_required_material


class PartnerDiscountTests(TestCase):
    def setUp(self):
        self.partner = Partner.objects.create(
            partner_type="Розничный магазин",
            partner_name="Тестовый партнёр",
            director="Иванов И.И.",
            email="test@example.com",
            telephone_number="+79990000000",
            legal_address="г. Новосибирск",
            inn=5400000000,
            rating=5,
        )
        product_type = ProductType.objects.create(
            product_type="Ламинат",
            ratio_product=Decimal("1.25"),
        )
        self.product = Product.objects.create(
            product_type=product_type,
            product_name="Ламинат Премиум",
            article=10101,
            minimum_cost_partner=Decimal("2500.00"),
        )

    def test_discount_without_sales(self):
        self.assertEqual(self.partner.discount_percent, 0)

    def test_discount_threshold(self):
        PartnerProduct.objects.create(
            partner=self.partner,
            product=self.product,
            production="Розничная точка",
            brand_name="Master Pol",
            product_value=50000,
            sale_date=date(2026, 4, 17),
        )
        self.assertEqual(self.partner.discount_percent, 10)


class MaterialCalculationTests(TestCase):
    def test_material_calculation_with_marriage_percent(self):
        result = calculate_required_material(
            product_quantity=10,
            ratio_product=Decimal("1.50"),
            marriage_percent=Decimal("5.00"),
        )
        self.assertEqual(result, Decimal("15.75"))
