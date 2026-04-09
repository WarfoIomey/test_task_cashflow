from typing import Any

from django.conf import settings
from django.contrib.auth.mixins import LoginRequiredMixin
from django.http import JsonResponse
from django.shortcuts import get_object_or_404
from django.db.models.query import QuerySet
from django.urls import reverse, reverse_lazy
from django.views.generic import (
    CreateView,
    DetailView,
    DeleteView,
    ListView,
    UpdateView,
)

from .forms import (
    CategoryForm,
    RecordForm,
    RecordFilterForm,
    StatusForm,
    SubcategoryForm,
    TypeForm,
)
from .mixins import OnlyAuthorMixin, UserAssignMixin
from .models import (
    Category,
    Record,
    Subcategory,
    Status,
    Type,
)


class RecordListView(LoginRequiredMixin, ListView):
    """Получение всех записей, с возможностью их отфильтровать."""

    model = Record
    template_name: str = 'cashflow/index.html'
    paginate_by: int = settings.PAGINATIONS

    def get_form(self):
        return RecordFilterForm(
                self.request.GET,
                user=self.request.user
            )

    def get_queryset(self) -> QuerySet[Any]:
        queryset = super().get_queryset().filter(user=self.request.user)
        form = self.get_form()
        filters = {}
        if form.is_valid():
            if start := form.cleaned_data.get('start_date'):
                filters['created_at__gte'] = start
            if end := form.cleaned_data.get('end_date'):
                filters['created_at__lte'] = end
            if status := form.cleaned_data.get('status'):
                filters['status'] = status
            if type_ := form.cleaned_data.get('type'):
                filters['type'] = type_
            if category := form.cleaned_data.get('category'):
                filters['category'] = category
        return queryset.filter(**filters)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["form"] = self.get_form()
        context["user_balance"] = self.request.user.balance
        return context


class RecordDetailView(LoginRequiredMixin, DetailView):
    """Обзор одной записи."""

    model = Record
    pk_url_kwarg = 'record_id'
    template_name = 'cashflow/detail.html'

    def get_queryset(self) -> QuerySet[Any]:
        return Record.objects.filter(user=self.request.user)


class RecordCreateView(
    UserAssignMixin,
    LoginRequiredMixin,
    CreateView
):
    """Создание новой записи."""

    model = Record
    form_class = RecordForm
    template_name = 'cashflow/create.html'
    success_url = reverse_lazy('cashflow:index')

    def get_form_kwargs(self):
        kwargs = super().get_form_kwargs()
        kwargs['user'] = self.request.user
        return kwargs


class RecordUpdateView(OnlyAuthorMixin, UpdateView):
    """Редактирование записи."""

    model = Record
    form_class = RecordForm
    template_name = 'cashflow/create.html'
    pk_url_kwarg = 'record_id'

    def get_form_kwargs(self):
        kwargs = super().get_form_kwargs()
        kwargs['user'] = self.request.user
        return kwargs

    def get_success_url(self) -> str:
        return reverse(
            'cashflow:record_detail',
            kwargs={'record_id': self.kwargs['record_id']}
        )


class RecordDeleteView(OnlyAuthorMixin, DeleteView):
    """Удаление записи."""

    model = Record
    pk_url_kwarg = 'record_id'
    template_name = 'cashflow/confirm_delete.html'
    success_url = reverse_lazy('cashflow:index')


class StatusListView(LoginRequiredMixin, ListView):
    """Получение всех статусов."""

    model = Status
    template_name = 'cashflow/list.html'
    paginate_by = settings.PAGINATIONS

    def get_queryset(self) -> QuerySet[Any]:
        return Status.objects.filter(
            user=self.request.user
        )


class StatusDetailView(LoginRequiredMixin, DetailView):
    """Обзор одного статуса."""

    model = Status
    template_name = 'cashflow/detail.html'
    pk_url_kwarg = 'status_id'

    def get_queryset(self) -> QuerySet[Any]:
        return Status.objects.filter(user=self.request.user)


class StatusCreateView(UserAssignMixin, LoginRequiredMixin, CreateView):
    """Создание статуса."""

    model = Status
    form_class = StatusForm
    template_name: str = 'cashflow/create_guide.html'
    success_url = reverse_lazy('cashflow:status')


class StatusUpdateView(OnlyAuthorMixin, UpdateView):
    """Изменение статуса."""

    model = Status
    form_class = StatusForm
    template_name: str = 'cashflow/create_guide.html'
    pk_url_kwarg = 'status_id'

    def get_success_url(self) -> str:
        return reverse(
            'cashflow:status_detail',
            kwargs={
                'status_id': self.kwargs['status_id']
            }
        )


class StatusDeleteView(OnlyAuthorMixin, DeleteView):
    """Удаление статуса."""

    model = Status
    template_name: str = 'cashflow/create_guide.html'
    pk_url_kwarg = 'status_id'
    success_url = reverse_lazy('cashflow:status')


class TypeListView(LoginRequiredMixin, ListView):
    """Получение списка типов."""

    model = Type
    template_name = 'cashflow/list.html'
    paginate_by = settings.PAGINATIONS

    def get_queryset(self) -> QuerySet[Any]:
        return Type.objects.filter(user=self.request.user)


class TypeCreateView(UserAssignMixin, LoginRequiredMixin, CreateView):
    """Создание типов."""

    model = Type
    form_class = TypeForm
    template_name: str = 'cashflow/create_guide.html'
    success_url = reverse_lazy('cashflow:type')


class TypeUpdateView(OnlyAuthorMixin, UpdateView):
    """Редактирование типов."""

    model = Type
    form_class = TypeForm
    template_name: str = 'cashflow/create_guide.html'
    pk_url_kwarg = 'type_id'

    def get_success_url(self) -> str:
        return reverse(
            'cashflow:type_detail',
            kwargs={
                'type_id': self.kwargs.get('type_id')
            }
        )


class TypeDeleteView(OnlyAuthorMixin, DeleteView):
    """Удаление типов."""

    model = Type
    template_name: str = 'cashflow/create_guide.html'
    pk_url_kwarg = 'type_id'
    success_url = reverse_lazy('cashflow:type')


class TypeDetailCategoryListView(LoginRequiredMixin, ListView):
    """Обзор типа со всеми его категориями."""

    model = Category
    template_name = 'cashflow/detail.html'
    paginate_by = settings.PAGINATIONS
    pk_url_kwarg = 'type_id'

    def get_queryset(self) -> QuerySet[Any]:
        return Category.objects.filter(
            type_id=self.kwargs.get('type_id'),
            user=self.request.user
        )

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['type'] = get_object_or_404(
            Type,
            id=self.kwargs.get('type_id'),
            user=self.request.user,
        )
        return context


class CategoryCreateView(LoginRequiredMixin, CreateView):
    """Создание категории."""

    model = Category
    form_class = CategoryForm
    template_name = 'cashflow/create_guide.html'

    def dispatch(self, request, *args, **kwargs):
        """Получаем тип, к которому будет привязана категория."""
        self.type_obj = get_object_or_404(
            Type,
            pk=kwargs['type_id'],
            user=request.user
        )
        return super().dispatch(request, *args, **kwargs)

    def form_valid(self, form):
        form.instance.type = self.type_obj
        form.instance.user = self.request.user
        return super().form_valid(form)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['type_id'] = self.type_obj.id
        context['type_title'] = self.type_obj.title
        return context

    def get_success_url(self):
        return reverse(
            'cashflow:type_detail',
            kwargs={'type_id': self.type_obj.id}
        )


class CategoryUpdateView(OnlyAuthorMixin, UpdateView):
    """Редактирование категории."""

    model = Category
    form_class = CategoryForm
    template_name = 'cashflow/create_guide.html'
    pk_url_kwarg = 'category_id'

    def get_success_url(self) -> str:
        return reverse(
            'cashflow:category_detail',
            kwargs={
                'type_id': self.kwargs.get('type_id'),
                'category_id': self.kwargs.get('category_id')
            }
        )


class CategoryDeleteView(OnlyAuthorMixin, DeleteView):
    """Удаление категории."""

    model = Category
    template_name: str = 'cashflow/create_guide.html'
    pk_url_kwarg = 'category_id'

    def get_success_url(self) -> str:
        return reverse(
            'cashflow:type_detail',
            kwargs={
                'type_id': self.kwargs.get('type_id'),
            }
        )


class CategoryDetailSubcategoryListView(LoginRequiredMixin, ListView):
    """Получение всех подкатегорий определенной категории."""

    model = Subcategory
    paginate_by: int = settings.PAGINATIONS
    pk_url_kwarg = 'category_id'
    template_name: str = 'cashflow/detail.html'

    def get_queryset(self) -> QuerySet[Any]:
        return Subcategory.objects.filter(
            category_id=self.kwargs['category_id'],
            user=self.request.user
        ).select_related('category')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['category'] = get_object_or_404(
            Category,
            id=self.kwargs['category_id'],
            user=self.request.user,
        )
        return context


class SubcategoryCreateView(LoginRequiredMixin, CreateView):
    """Создание подкатегории."""

    model = Subcategory
    form_class = SubcategoryForm
    template_name: str = 'cashflow/create_guide.html'

    def dispatch(self, request, *args, **kwargs):
        """Получаем категорию, к которому будет привязана подкатегория."""
        self.category_obj = get_object_or_404(
            Category,
            pk=kwargs['category_id'],
            user=request.user
        )
        return super().dispatch(request, *args, **kwargs)

    def form_valid(self, form):
        form.instance.category = self.category_obj
        form.instance.user = self.request.user
        return super().form_valid(form)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['category_id'] = self.category_obj.id
        context['category_title'] = self.category_obj.title
        return context

    def get_success_url(self):
        return reverse(
            'cashflow:category_detail',
            kwargs={
                'type_id': self.category_obj.type.id,
                'category_id': self.category_obj.id
            }
        )


class SubcategoryUpdateView(OnlyAuthorMixin, UpdateView):
    """Редактирование подкатегории."""

    model = Subcategory
    form_class = SubcategoryForm
    template_name = 'cashflow/create_guide.html'
    pk_url_kwarg = 'subcategory_id'

    def get_success_url(self) -> str:
        return reverse(
            'cashflow:subcategory_detail',
            kwargs={
                'type_id': self.kwargs.get('type_id'),
                'category_id': self.kwargs.get('category_id'),
                'subcategory_id': self.kwargs.get('subcategory_id')
            }
        )


class SubcategoryDeleteView(OnlyAuthorMixin, DeleteView):
    """Удаление подкатегории."""

    model = Subcategory
    template_name: str = 'cashflow/create_guide.html'
    pk_url_kwarg = 'subcategory_id'

    def get_success_url(self) -> str:
        return reverse(
            'cashflow:category_detail',
            kwargs={
                'type_id': self.kwargs.get('type_id'),
                'category_id': self.kwargs.get('category_id'),
            }
        )


class SubcategoryDetailView(LoginRequiredMixin, DetailView):
    """Обзор подкатегории."""

    model = Subcategory
    pk_url_kwarg = 'subcategory_id'
    template_name = 'cashflow/detail.html'

    def get_queryset(self) -> QuerySet[Any]:
        return Subcategory.objects.filter(user=self.request.user)


def load_categories(request):
    """Динамическая подгрузка категорий для создания записи."""
    type_id = request.GET.get('type_id')
    categories = Category.objects.filter(
        type_id=type_id,
        user=request.user
    ).values('id', 'title')
    return JsonResponse(list(categories), safe=False)


def load_subcategories(request):
    """Динамическая подгрузка подкатегории для создания записи."""
    category_id = request.GET.get('category_id')
    subcategories = Subcategory.objects.filter(
        category_id=category_id,
        user=request.user,
    ).values('id', 'title')
    return JsonResponse(list(subcategories), safe=False)
