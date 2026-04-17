from django.urls import path

from partners import views

app_name = "partners"

urlpatterns = [
    path("", views.partner_list, name="list"),
    path("partners/add/", views.partner_create, name="add"),
    path("partners/<int:partner_id>/edit/", views.partner_update, name="edit"),
    path("partners/<int:partner_id>/history/", views.partner_history, name="history"),
]
