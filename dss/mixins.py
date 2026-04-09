from typing import Any

from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.http import Http404
from django.db.models.query import QuerySet


class UserFormMixin:
    """Миксин для фильтрации."""

    def user_queryset(self, model, user) -> QuerySet[Any]:
        """Возвращает queryset, отфильтрованный по пользователю."""
        return model.objects.filter(user=user)


class UserAssignMixin:
    """Миксин для автоматического назначения пользователя."""

    def form_valid(self, form):
        """Назначает текущего пользователя полю user перед сохранением."""
        form.instance.user = self.request.user
        return super().form_valid(form)


class OnlyAuthorMixin(LoginRequiredMixin, UserPassesTestMixin):
    """Миксин для измениния записей только автором записей."""

    def handle_no_permission(self):
        raise Http404("Страница не найдена")

    def test_func(self):
        object = self.get_object()
        return object.user == self.request.user
