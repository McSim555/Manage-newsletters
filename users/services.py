from django.core.cache import cache

from users.models import User
from config.settings import CACHE_ENABLED


def get_user_list_from_cache():
    if not CACHE_ENABLED:
        return User.objects.all()
    key = "user_list"
    users = cache.get(key)
    if users is not None:
        return users
    users = User.objects.all()
    cache.set(key, users, 60)
    return users
