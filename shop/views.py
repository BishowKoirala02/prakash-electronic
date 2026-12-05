from django.shortcuts import render, get_object_or_404, redirect
from django.db.models import Q
from django.views.decorators.http import require_POST
from .models import Category, Product, SiteContent


def common(request):
    return {
        'content': SiteContent.objects.first() or SiteContent(),
        'count': len(request.session.get('enquiry', [])),
    }


def home(request):
    q = request.GET.get('q', '').strip()
    cat = request.GET.get('category', '')
    products = Product.objects.filter(published=True)
    if q:
        products = products.filter(
            Q(name__icontains=q) | Q(brand__icontains=q) |
            Q(model_number__icontains=q) | Q(description__icontains=q)
        )
    if cat.isdigit():
        products = products.filter(category_id=int(cat))
    return render(request, 'shop/home.html', {
        **common(request), 'products': products,
        'categories': Category.objects.all(), 'q': q, 'cat': cat,
    })


def product(request, pk):
    return render(request, 'shop/product.html', {
        **common(request),
        'p': get_object_or_404(Product, pk=pk, published=True),
    })


def enquiry(request):
    return render(request, 'shop/enquiry.html', {
        **common(request),
        'products': Product.objects.filter(pk__in=request.session.get('enquiry', []), published=True),
    })


@require_POST
def add(request, pk):
    get_object_or_404(Product, pk=pk, published=True)
    request.session['enquiry'] = list(set(request.session.get('enquiry', []) + [pk]))
    return redirect('enquiry')


@require_POST
def remove(request, pk):
    request.session['enquiry'] = [x for x in request.session.get('enquiry', []) if x != pk]
    return redirect('enquiry')


# ---------- NEW ----------
def page(template):
    def view(request):
        return render(request, template, common(request))
    return view


about = page('shop/about.html')
faq = page('shop/faq.html')
warranty = page('shop/warranty.html')
shipping = page('shop/shipping.html')
contact = page('shop/contact.html')


def category(request, pk):
    cat = get_object_or_404(Category, pk=pk)
    return render(request, 'shop/category.html', {
        **common(request), 'cat': cat,
        'categories': Category.objects.all(),
        'products': Product.objects.filter(published=True, category=cat),
    })


def deals(request):
    products = Product.objects.filter(published=True, offer_price__isnull=False)
    return render(request, 'shop/deals.html', {**common(request), 'products': products})