from django.contrib import admin

from .models import Category, Subcategory, Type, Status, Record


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    """Кастомная админка для модели Category."""

    list_display = (
        'id',
        'title',
        'user',
        'description',
        'type',
    )
    list_filter = ('user', 'type')
    search_fields = ('title', 'description')


@admin.register(Subcategory)
class SubcategoryAdmin(admin.ModelAdmin):
    """Кастомная админка для модели Subcategory."""

    list_display = (
        'id',
        'title',
        'user',
        'category',
        'description',
    )
    list_filter = ('user', 'category')
    search_fields = ('title', 'description')


@admin.register(Type)
class TypeAdmin(admin.ModelAdmin):
    """Кастомная админка для модели Type."""

    list_display = (
        'id',
        'title',
        'user',
        'description',
    )
    list_filter = ('user',)
    search_fields = ('title', 'description')


@admin.register(Status)
class StatusAdmin(admin.ModelAdmin):
    """Кастомная админка для модели Status."""

    list_display = (
        'id',
        'title',
        'user',
        'description',
    )
    list_filter = ('user',)
    search_fields = ('title', 'description')


@admin.register(Record)
class RecordAdmin(admin.ModelAdmin):
    """Кастомная админка для модели Record."""

    list_display = (
        'id',
        'created_at',
        'user',
        'status',
        'type',
        'category',
        'subcategory',
        'comment',
        'amount',
    )
    list_filter = ('user', 'category', 'subcategory', 'type', 'status')
    date_hierarchy = 'created_at'
    search_fields = ('comment', 'amount')
