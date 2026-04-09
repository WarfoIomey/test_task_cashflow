from decimal import Decimal

from django.contrib.auth import get_user_model
from django.db import models
from django.utils import timezone

import dss.constants as constants


User = get_user_model()


class Type(models.Model):
    """Тип денежных средств."""

    title = models.CharField(
        max_length=constants.MAX_TYPE_LENGTH,
        verbose_name='Тип',
        help_text=(
            'Укажите тип денежных средств. '
            f'Не более {constants.MAX_TYPE_LENGTH} символов'
        ),
    )
    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        verbose_name='Автор типа',
        help_text='Выберите автора типа',
        related_name='type',
    )
    description = models.TextField(
        verbose_name='Описание',
        help_text='Укажите описание типа',
        blank=True,
    )

    class Meta:
        ordering = ['id']
        verbose_name = 'Тип денежных средств'
        verbose_name_plural = 'Типы денежных средств'

    def __str__(self):
        return self.title


class Category(models.Model):
    """Модель категорий."""

    title = models.CharField(
        max_length=constants.MAX_CATEGORY_LENGTH,
        verbose_name='Название категории',
        help_text=(
            'Укажите название категории. '
            f'Не более {constants.MAX_CATEGORY_LENGTH} символов'
        ),
    )
    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        verbose_name='Автор категории',
        help_text='Выберите автора категории',
        related_name='category',
    )
    description = models.TextField(
        verbose_name='Описание',
        help_text='Укажите описание категории',
        blank=True,
    )
    type = models.ForeignKey(
        Type,
        on_delete=models.CASCADE,
        verbose_name='Тип',
        help_text='Выберите тип денежных средств',
    )

    class Meta:
        ordering = ['id']
        verbose_name = 'Категория'
        verbose_name_plural = 'Категории'

    def __str__(self):
        return self.title


class Subcategory(models.Model):
    """Модель подкатегорий."""

    title = models.CharField(
        max_length=constants.MAX_SUBCATEGORY_LENGTH,
        verbose_name='Название подкатегории',
        help_text=(
            'Название подкатегории. '
            f'Не более {constants.MAX_SUBCATEGORY_LENGTH} символов'
        ),
    )
    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        verbose_name='Автор подкатегории',
        help_text='Выберите автора подкатегории',
        related_name='subcategory',
    )
    category = models.ForeignKey(
        Category,
        on_delete=models.CASCADE,
        verbose_name='Категория',
        help_text='Выберите категорию денежных средств',
    )
    description = models.TextField(
        verbose_name='Описание',
        help_text='Укажите описание подкатегории',
        blank=True
    )

    class Meta:
        ordering = ['id']
        verbose_name = 'Подкатегория'
        verbose_name_plural = 'Подкатегории'

    def __str__(self):
        return self.title


class Status(models.Model):
    """Модель статуса денежных средств."""

    title = models.CharField(
        max_length=constants.MAX_STATUS_LENGTH,
        verbose_name='Название',
        help_text=(
            'Укажите название статуса. '
            f'Не более {constants.MAX_STATUS_LENGTH} символов'
        ),
    )
    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        verbose_name='Автор статуса',
        help_text='Выберите автора статуса',
    )
    description = models.TextField(
        verbose_name='Описание',
        help_text='Укажите описание статуса',
        blank=True,
    )

    class Meta:
        ordering = ['id']
        verbose_name = 'Статус денежных средств'
        verbose_name_plural = 'Статус денежных средств'

    def __str__(self):
        return self.title


class Record(models.Model):
    """Модель записи пользователя."""

    created_at = models.DateField(
        default=timezone.now,
        help_text=(
            'Время создания записи, создается автоматически '
            'при создании записи, но можно изменить вручную'
        ),
        verbose_name='Дата и время создания',
        editable=True
    )
    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        verbose_name='Автор записи',
        help_text='Укажиет автора записи',
        related_name='records',
    )
    status = models.ForeignKey(
        Status,
        on_delete=models.SET_NULL,
        verbose_name='Статус',
        help_text=(
            'Выберите статус записи, при удалении '
            'статуса будет установлен null'
        ),
        null=True,
        blank=True,
    )
    type = models.ForeignKey(
        'Type',
        on_delete=models.CASCADE,
        verbose_name='Тип',
        help_text='Выберите тип записи',
        blank=False,
    )
    category = models.ForeignKey(
        'Category',
        on_delete=models.CASCADE,
        verbose_name='Категория',
        help_text='Выберите категорию записи',
        blank=False
    )
    subcategory = models.ForeignKey(
        'Subcategory',
        on_delete=models.CASCADE,
        verbose_name='Подкатегория',
        help_text='Выберите подкатегорию записи',
        blank=False

    )
    comment = models.TextField(
        help_text='Напишите комментарий',
        verbose_name='Комментарий',
        blank=True,
    )
    amount = models.DecimalField(
        default=Decimal(constants.DEFAULT_AMOUNT),
        help_text=(
            'Выберите сумму в рублях. '
            f'По умолчанию {constants.DEFAULT_AMOUNT}'
        ),
        verbose_name='Сумма',
        max_digits=constants.MAX_DIGITS,
        decimal_places=constants.DECIMAL_PLACES,
        blank=False,
    )

    class Meta:
        ordering = ['id']
        verbose_name = 'Запись'
        verbose_name_plural = 'Записи'

    def __str__(self):
        return f'{self.user} - {self.status} - {self.type} - {self.category}'
