from django.shortcuts import render, redirect, get_object_or_404
from .forms import OrderForm
from .models import Order, OrderItem

def create_order(request):
    cart = request.session.get("cart", {})

    if request.method == "POST":
        form = OrderForm(request.POST)
        if form.is_valid():
            order = form.save()

            # зберігаємо страви з кошика
            for dish_id, item in cart.items():
                OrderItem.objects.create(
                    order=order,
                    dish_id=dish_id,
                    quantity=item["quantity"],
                    price=item["price"],
                )

            # очищаємо кошик після замовлення
            request.session["cart"] = {}

            return redirect("order_confirm", order_id=order.id)
    else:
        form = OrderForm()

    return render(request, "order/order_form.html", {"form": form, "cart": cart})


def order_confirm(request, order_id):
    order = get_object_or_404(Order, id=order_id)
    return render(request, "order/order_confirm.html", {"order": order})

from django.contrib.auth.decorators import login_required

@login_required
def order_history(request):
    orders = request.user.orders.all().order_by("-created_at")
    return render(request, "order/order_history.html", {"orders": orders})

@login_required
def repeat_order(request, order_id):
    old_order = get_object_or_404(Order, id=order_id, user=request.user)

    new_order = Order.objects.create(
        user=request.user,
        name=old_order.name,
        phone=old_order.phone,
        address=old_order.address,
        payment_method=old_order.payment_method,
    )

    for item in old_order.items.all():
        OrderItem.objects.create(
            order=new_order,
            dish=item.dish,
            quantity=item.quantity,
            price=item.price,
        )

    return redirect("order_confirm", order_id=new_order.id)
