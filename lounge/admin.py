from django.contrib import admin

from .models import  *


class MenuItemInline(admin.TabularInline):
    model = MenuItem
    extra = 1
    fields = ('order', 'name', 'price', 'tags', 'is_available')


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('name', 'slug', 'order', 'is_active')
    list_editable = ('order', 'is_active')
    prepopulated_fields = {'slug': ('name',)}
    inlines = [MenuItemInline]


@admin.register(MenuItem)
class MenuItemAdmin(admin.ModelAdmin):
    list_display = ('name', 'category', 'price', 'tags', 'order', 'is_available')
    list_editable = ('price', 'order', 'is_available')
    list_filter = ('category', 'is_available')
    search_fields = ('name', 'description', 'search_keywords')
