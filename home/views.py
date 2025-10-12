from django.shortcuts import render
from menu.models import Dish
# Create your views here.

def home_view(request):
    query = request.GET.get("q")  # беремо параметр з URL ?q=...
    if query:
        dishes = Dish.objects.filter(name__icontains=query)  # пошук по назві
    else:
        dishes = Dish.objects.all()  # якщо пошуку нема — показати всі

    return render(request, "home.html", {"dishes": dishes, "query": query})