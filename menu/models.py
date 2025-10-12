from django.db import models
from django.conf import settings
from django.core.validators import FileExtensionValidator
from django.core.exceptions import ValidationError

class Category(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name


class Dish(models.Model):
    TYPE_CHOICES = [
        ('image', 'Зображення'),
    ]
    category = models.ForeignKey(Category, on_delete=models.CASCADE, related_name="dishes")
    name = models.CharField(max_length=100)
    type = models.CharField(max_length=10, choices=TYPE_CHOICES)
    file = models.FileField(
        upload_to='menu/',
        blank=True,
        null=True,
        validators=[
            FileExtensionValidator(allowed_extensions=['jpg', 'webp', 'jpeg', 'png', 'mp4', 'avi', 'mov', 'mkv'])]
    )
    price = models.DecimalField(max_digits=6, decimal_places=2)
    description = models.TextField(blank=True)

    def clean(self):
        if not self.file:
            raise ValidationError(f"Для типу '{self.get_type_display()}' необхідно завантажити файл.")
        if self.type == 'image' and self.file:
            if not any(self.file.name.lower().endswith(ext) for ext in ['jpg', 'webp', 'jpeg', 'png']):
                raise ValidationError("Для типу 'Зображення' дозволені лише файли .jpg, .jpeg, .png.")


    def __str__(self):
        return self.name

class Comment(models.Model):
    dish = models.ForeignKey(Dish, on_delete=models.CASCADE, related_name='comments')
    author = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    content = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f'Коментар від {self.author.username}'