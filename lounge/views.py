from django.shortcuts import get_object_or_404, render

from .models import Category, MenuItem


def home(request):
    return render(request, 'lounge/index.html')


def menu(request):
    categories = Category.objects.filter(is_active=True)
    items = MenuItem.objects.filter(is_available=True, category__is_active=True).select_related('category')
    search_items = [
        {
            'name': item.name,
            'price': item.price_display,
            'img': item.image_url or item.category.image_url,
            'keys': ' '.join([item.search_keywords, item.tags, item.description]),
            'category': item.category.name,
            'categoryKeys': item.category.search_keywords,
            'url': item.category.get_absolute_url(),
        }
        for item in items
    ]
    return render(request, 'lounge/menu.html', {
        'categories': categories,
        'search_items': search_items,
    })


def category(request, slug):
    category = get_object_or_404(Category, slug=slug, is_active=True)
    items = list(category.items.filter(is_available=True))
    filters = []
    for item in items:
        for tag in item.tag_list:
            if tag not in filters:
                filters.append(tag)
    return render(request, 'lounge/category.html', {
        'category': category,
        'items': items,
        'filters': filters if len(filters) > 1 else [],
    })
