from decimal import Decimal

from django.contrib.auth.models import AbstractUser
from django.db import models
from django.db.models import Sum

import users.constants as constants


class User(AbstractUser):
    """Модель пользователя."""

    username = models.CharField(
        max_length=constants.USERNAME_MAX_LENGTH,
        verbose_name='Логин пользователя',
        help_text='Укажите логин пользователя',
        unique=True,
        error_messages={
            'unique': 'Пользователь с таким логином уже существует.'
        },
        blank=False,
    )
    balance = models.DecimalField(
        default=Decimal(constants.DEFAULT_BALANCE),
        help_text=f'По умолчанию {constants.DEFAULT_BALANCE}',
        verbose_name='Баланс',
        max_digits=constants.MAX_DIGITS,
        decimal_places=constants.DECIMAL_PLACES,
        blank=False,
    )

    class Meta:
        ordering = ['-id']
        verbose_name = 'Пользователь'
        verbose_name_plural = 'Пользователи'

    def __str__(self):
        return f'{self.username} - {self.balance}'

    def update_balance(self, amount, operation_type):
        """Обновляет баланс при создании/изменении записи."""
        if operation_type == 'Пополнение':
            self.balance += amount
        elif operation_type == 'Списание':
            self.balance -= amount
        self.save(update_fields=['balance'])

    def get_total_income(self):
        """Возвращает сумму всех доходов пользователя."""
        from dss.models import Record
        total = Record.objects.filter(
            user=self,
            type__title='Пополнение'
        ).aggregate(Sum('amount'))['amount__sum']
        return total or Decimal('0')

    def get_total_expense(self):
        """Возвращает сумму всех расходов пользователя."""
        from dss.models import Record
        total = Record.objects.filter(
            user=self,
            type__title='Списание'
        ).aggregate(Sum('amount'))['amount__sum']
        return total or Decimal('0')

    def get_financial_stats(self):
        """Возвращает полную финансовую статистику."""
        return {
            'total_income': self.get_total_income(),
            'total_expense': self.get_total_expense(),
            'balance': self.balance,
        }
