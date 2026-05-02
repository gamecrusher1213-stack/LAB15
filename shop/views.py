from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from .models import Category, Product, Review
from .forms import CategoryForm, ProductForm, ReviewForm


def home(request):
    categories = Category.objects.all()
    return render(request, 'shop/home.html', {'categories': categories})

def product_list(request):
    products = Product.objects.all()
    return render(request, 'shop/catalog.html', {'products': products})

def product_detail(request, pk):
    product = get_object_or_404(Product, pk=pk)
    reviews = Review.objects.filter(product=product)
    return render(request, 'shop/detail.html', {'product': product, 'reviews': reviews})

@login_required
def create_category(request):
    if request.method == "POST":
        form = CategoryForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('home')
    else:
        form = CategoryForm()
    return render(request, 'shop/create_form.html', {'form': form, 'title': 'Новая категория'})

@login_required
def create_product(request):
    if request.method == "POST":
        form = ProductForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('catalog')
    else:
        form = ProductForm()
    return render(request, 'shop/create_form.html', {'form': form, 'title': 'Новый товар'})

@login_required
def add_review(request, pk):
    product = get_object_or_404(Product, pk=pk)
    if request.method == "POST":
        form = ReviewForm(request.POST)
        if form.is_valid():
            review = form.save(commit=False)
            review.product = product
            review.save()
            return redirect('detail', pk=pk)
    else:
        form = ReviewForm()
    return render(request, 'shop/create_form.html', {'form': form, 'title': f'Отзыв для {product.title}'})


# --- Аутентификация ---

def register_view(request):
    if request.method == "POST":
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('home')
    else:
        form = UserCreationForm()
    return render(request, 'shop/register.html', {'form': form})

def login_view(request):
    error = None
    if request.method == "POST":
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            return redirect('home')
        else:
            error = 'Неверный логин или пароль'
    return render(request, 'shop/login.html', {'error': error})

def logout_view(request):
    logout(request)
    return redirect('home')