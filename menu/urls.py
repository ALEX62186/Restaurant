from django.urls import path
from . import views

name = 'menu'

urlpatterns = [
    path("", views.menu_view, name="menu"),
    path("menu/create-category/", views.create_category_view, name="create_category"),
    path("menu/<int:category_id>/", views.category_detail_view, name="category_detail"),
    path('<int:dish_id>/', views.dish_detail, name='dish_detail'),
    path("menu/<int:category_id>/add-dish/", views.create_dish_view, name="create_dish"),

    path("cart/", views.view_cart, name="view_cart"),
    path("cart/add/<int:dish_id>/", views.add_to_cart, name="add_to_cart"),
    path("cart/update/<int:dish_id>/", views.update_cart, name="update_cart"),
    path("cart/remove/<int:dish_id>/", views.remove_from_cart, name="remove_from_cart"),
]
