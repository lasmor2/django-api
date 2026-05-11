"""Handlers for core signals."""
from store.signals import order_created
from django.dispatch import receiver


@receiver(order_created)
def on_order_created(sender, **kwargs):
    print(kwargs.get('order_id'))
