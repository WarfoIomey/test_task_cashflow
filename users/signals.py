# users/signals.py
from django.db.models.signals import post_save
from django.dispatch import receiver
from django.contrib.auth import get_user_model
from dss.models import Type

User = get_user_model()


@receiver(post_save, sender=User)
def create_default_types(sender, instance, created, **kwargs):
    """Создает стандартные типы для нового пользователя."""
    if created:
        Type.objects.create(
            title='Пополнение',
            description='Доходные операции, поступления денежных средств',
            user=instance
        )
        Type.objects.create(
            title='Списание',
            description='Расходные операции, траты денежных средств',
            user=instance
        )