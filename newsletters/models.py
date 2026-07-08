from django.db import models


class Recipient(models.Model):
    full_name = models.CharField(
        max_length=200,
        unique=True,
        verbose_name="Ф.И.О.",
        help_text="Введите фамилию, имя, отчество",
    )
    e_mail = models.EmailField(
        verbose_name="E-mail",
        help_text="Введите e-mail",
        blank=True,
        null=True,
    )
    comment = models.TextField(
        verbose_name="Комментарий",
        max_length=500,
        blank=True,
        null=True,
    )

    class Meta:
        verbose_name = "Получатель рассылки"
        verbose_name_plural = "Получатели рассылки"
        ordering = ["e_mail", "full_name"]

    def __str__(self):
        return self.full_name
