from __future__ import annotations

from django.contrib import messages
from django.http import HttpRequest, HttpResponse
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_http_methods

from partners.forms import PartnerForm
from partners.models import Partner, PartnerProduct


def partner_list(request: HttpRequest) -> HttpResponse:
    partners = Partner.objects.all()
    return render(
        request,
        "partners/partner_list.html",
        {"partners": partners, "page_title": "Список партнёров"},
    )


@require_http_methods(["GET", "POST"])
def partner_create(request: HttpRequest) -> HttpResponse:
    form = PartnerForm(request.POST or None)
    if request.method == "POST":
        if form.is_valid():
            form.save()
            messages.success(request, "Партнёр успешно добавлен.")
            return redirect("partners:list")
        messages.error(request, "Исправьте ошибки в форме и повторите сохранение.")
    return render(
        request,
        "partners/partner_form.html",
        {"form": form, "page_title": "Добавление партнёра", "form_title": "Новый партнёр"},
    )


@require_http_methods(["GET", "POST"])
def partner_update(request: HttpRequest, partner_id: int) -> HttpResponse:
    partner = get_object_or_404(Partner, pk=partner_id)
    form = PartnerForm(request.POST or None, instance=partner)
    if request.method == "POST":
        if form.is_valid():
            form.save()
            messages.success(request, "Данные партнёра обновлены.")
            return redirect("partners:list")
        messages.error(request, "Не удалось сохранить изменения. Проверьте введённые данные.")
    return render(
        request,
        "partners/partner_form.html",
        {
            "form": form,
            "partner": partner,
            "page_title": "Редактирование партнёра",
            "form_title": f"Редактирование: {partner.partner_name}",
        },
    )


def partner_history(request: HttpRequest, partner_id: int) -> HttpResponse:
    partner = get_object_or_404(Partner, pk=partner_id)
    history = PartnerProduct.objects.filter(brand_name=partner.partner_name).select_related(
        "product",
        "product__product_type",
    )
    return render(
        request,
        "partners/partner_history.html",
        {
            "partner": partner,
            "history": history,
            "page_title": f"История продаж: {partner.partner_name}",
        },
    )


def csrf_failure(request: HttpRequest, reason: str = "") -> HttpResponse:
    messages.error(
        request,
        "Сессия формы истекла. Обновите страницу и повторите действие.",
    )
    return redirect("partners:list")
