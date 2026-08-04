from django.core.cache import cache

from newsletters.models import Message
from config.settings import CACHE_ENABLED


def get_message_list_from_cache():
    if not CACHE_ENABLED:
        return Message.objects.all()
    key = "message_list"
    messages = cache.get(key)
    if messages is not None:
        return messages
    messages = Message.objects.all()
    cache.set(key, messages, 60)
    return messages


def get_message_detail_from_cache():
    if not CACHE_ENABLED:
        return Message.objects.all()
    key = "message_detail"
    message = cache.get(key)
    if message is not None:
        return message
    message = Message.objects.all()
    cache.set(key, message, 60)
    return message
