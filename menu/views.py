from django.shortcuts import render, redirect, get_object_or_404
from .models import Category, Dish
from .forms import CategoryForm, DishForm, CommentForm
from django.contrib.admin.views.decorators import staff_member_required
from django.contrib.auth.decorators import login_required

#Категорії
def menu_view(request):
    categories = Category.objects.all()
    return render(request, "menu/menu_list.html", {"categories": categories})


@staff_member_required
def create_category_view(request):
    if request.method == "POST":
        form = CategoryForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("menu")
    else:
        form = CategoryForm()
    return render(request, "menu/create_category.html", {"form": form})


def category_detail_view(request, category_id):
    category = get_object_or_404(Category, id=category_id)
    dishes = category.dishes.all()
    return render(request, "menu/category_detail.html", {"category": category, "dishes": dishes})

#Страви
@staff_member_required
def create_dish_view(request, category_id):
    category = get_object_or_404(Category, id=category_id)
    if request.method == "POST":
        form = DishForm(request.POST, request.FILES)
        if form.is_valid():
            dish = form.save(commit=False)
            dish.category = category
            dish.save()
            return redirect("category_detail", category_id=category.id)
    else:
        form = DishForm()
    return render(request, "menu/menu_create.html", {"form": form, "category": category})

#Коментар
@login_required
def dish_detail(request, dish_id):
    dish = get_object_or_404(Dish, id=dish_id)
    comments = dish.comments.order_by('created_at')
    form = CommentForm()

    if request.method == 'POST':
        form = CommentForm(request.POST)
        if form.is_valid():
            comment = form.save(commit=False)
            comment.dish = dish
            comment.author = request.user
            comment.save()
            return redirect('dish_detail', dish_id=dish.id)

    return render(request, 'menu/dish_detail.html', {
        'dish': dish,
        'comments': comments,
        'form': form
    })

#Кошик
def add_to_cart(request, dish_id):
    dish = get_object_or_404(Dish, id=dish_id)
    cart = request.session.get("cart", {})

    if str(dish_id) in cart:
        cart[str(dish_id)]["quantity"] += 1
    else:
        cart[str(dish_id)] = {
            "name": dish.name,
            "price": float(dish.price),
            "quantity": 1,
        }

    request.session["cart"] = cart
    return redirect("view_cart")


def update_cart(request, dish_id):
    cart = request.session.get("cart", {})
    if str(dish_id) in cart:
        quantity = int(request.POST.get("quantity", 1))
        if quantity > 0:
            cart[str(dish_id)]["quantity"] = quantity
        else:
            cart.pop(str(dish_id))
        request.session["cart"] = cart
    return redirect("view_cart")


def remove_from_cart(request, dish_id):
    cart = request.session.get("cart", {})
    if str(dish_id) in cart:
        cart.pop(str(dish_id))
        request.session["cart"] = cart
    return redirect("view_cart")


def view_cart(request):
    cart = request.session.get("cart", {})
    total = sum(item["price"] * item["quantity"] for item in cart.values())
    return render(request, "menu/cart.html", {"cart": cart, "total": total})