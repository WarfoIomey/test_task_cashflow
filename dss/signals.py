from django.db.models.signals import post_save, post_delete
from django.dispatch import receiver
from .models import Record


@receiver(post_save, sender=Record)
def update_balance_on_save(sender, instance, created, **kwargs):
    """Обновляет баланс при создании/изменении записи."""
    if created:
        print('Изменил')
        instance.user.update_balance(instance.amount, instance.type.title)
    else:
        pass


@receiver(post_delete, sender=Record)
def update_balance_on_delete(sender, instance, **kwargs):
    """Обновляет баланс при удалении записи."""
    if instance.type.title == 'Пополнение':
        instance.user.balance -= instance.amount
    else:
        instance.user.balance += instance.amount
    instance.user.save(update_fields=['balance'])