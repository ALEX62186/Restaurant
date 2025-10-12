from django.urls import path
from . import views

urlpatterns = [
    path("create/", views.create_order, name="create_order"),
    path("confirm/<int:order_id>/", views.order_confirm, name="order_confirm"),
    path("history/", views.order_history, name="order_history"),
    path("repeat/<int:order_id>/", views.repeat_order, name="repeat_order"),
]
