from django.contrib.auth.models import AbstractUser
from django.db import models


class User(AbstractUser):
    username = models.CharField(unique=True, max_length=20, null=True, blank=True)
    email = models.EmailField(
        unique=True,
        verbose_name="E-mail",
        help_text="На данный e-mail будет отправлено письмо для подтверждения указанного e_mail",
    )


    token = models.CharField(
        max_length=100, verbose_name="Токен", null=True, blank=True
    )

    USERNAME_FIELD = "username"
    REQUIRED_FIELDS = []

    class Meta:
        verbose_name = "Пользователь"
        verbose_name_plural = "Пользователи"
        permissions = [
            ('can_block_user', 'Может блокировать пользователей'),
        ]

    def __str__(self):
        return self.email
