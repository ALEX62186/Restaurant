from django.db import models
from django.conf import settings
from menu.models import Dish   # припустимо, що страви у додатку menu

class Order(models.Model):
    PAYMENT_CHOICES = [
        ('online', 'Онлайн оплата'),
        ('cash', 'Готівка при отриманні'),
    ]
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="orders",
        null=True,
        blank=True
    )
    name = models.CharField(max_length=100, verbose_name="Ім’я")
    phone = models.CharField(max_length=20, verbose_name="Телефон")
    address = models.CharField(max_length=255, verbose_name="Адреса доставки")
    payment_method = models.CharField(max_length=10, choices=PAYMENT_CHOICES, verbose_name="Спосіб оплати")
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Замовлення #{self.id} від {self.name}"

    def total_price(self):
        return sum(item.total() for item in self.items.all())


class OrderItem(models.Model):
    order = models.ForeignKey(Order, related_name="items", on_delete=models.CASCADE)
    dish = models.ForeignKey(Dish, on_delete=models.CASCADE)
    quantity = models.PositiveIntegerField(default=1)
    price = models.DecimalField(max_digits=8, decimal_places=2)

    def total(self):
        return self.price * self.quantity

    def __str__(self):
        return f"{self.dish.name} x {self.quantity}"
