from django.shortcuts import render, redirect, get_object_or_404
from .models import Product
from .form import ProductForm

def add_data(request):
    if request.method == 'POST':
        form = ProductForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('/')
        else:
            form = ProductForm()


        return render(request, 'add_data/add_data.html', {'form': form})

def delete_data(request, id):
    product = get_object_or_404(Product, id=id)
    product.delete()
    return redirect('/')

def edit_product(request, product_id):
    # Получаем продукт по ID
    product = get_object_or_404(Product, id=product_id)

    if request.method == 'POST':
        # Обновляем поля напрямую из POST-данных
        product.name = request.POST.get('name')
        product.description = request.POST.get('description')
        product.price = request.POST.get('price')
        product.stock = request.POST.get('stock')
        product.category_id = request.POST.get('category')  # category — это ID категории

        # Сохраняем изменения
        product.save()

        # Перенаправляем на главную страницу (список продуктов)
        return redirect('product_list')

    # Если GET-запрос — отображаем форму с текущими данными
    return render(request, 'edit_product.html', {'product': product})