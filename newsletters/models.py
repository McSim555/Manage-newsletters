from django.core.exceptions import ValidationError
from django.db import models
from django.utils import timezone
from users.models import User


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
    owner = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        verbose_name="Владелец",
        related_name="recipients",
        null=True,
        blank=True,
    )

    class Meta:
        verbose_name = "Получатель рассылки"
        verbose_name_plural = "Получатели рассылки"
        ordering = ["e_mail", "full_name"]

    def __str__(self):
        return self.full_name


class Message(models.Model):
    subject = models.CharField(
        max_length=200,
        unique=True,
        verbose_name="Тема сообщения",
        help_text="Введите тему письма",
    )
    text = models.TextField(
        verbose_name="Текст сообщения",
        max_length=500,
        blank=True,
        null=True,
    )
    owner = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        verbose_name="Владелец",
        related_name="messages",
        null=True,
        blank=True,
    )

    class Meta:
        verbose_name = "Сообщение"
        verbose_name_plural = "Сообщения"
        ordering = ["subject"]

    def __str__(self):
        return self.subject


class Mailing(models.Model):
    # STATUS_CHOICES = (
    #     ('created', 'Создана'),
    #     ('started', 'Запущена'),
    #     ('completed', 'Завершена'),
    # )

    id = models.AutoField(primary_key=True, verbose_name="ID рассылки")
    start_datetime = models.DateTimeField(
        verbose_name="Начало рассылки", help_text="Формат YYYY-MM-DD HH:MM:SS"
    )
    end_datetime = models.DateTimeField(
        verbose_name="Окончание рассылки", help_text="Формат YYYY-MM-DD HH:MM:SS"
    )
    status = models.CharField(
        verbose_name="Статус рассылки", max_length=20, default="Создана"
    )
    message = models.ForeignKey(
        Message,
        verbose_name="Сообщение",
        on_delete=models.CASCADE,
        related_name="mailings",
    )
    recipients = models.ManyToManyField(
        Recipient, verbose_name="Получатели", related_name="mailings"
    )
    owner = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        verbose_name="Владелец",
        related_name="mailings",
        null=True,
        blank=True,
    )

    class Meta:
        verbose_name = "Рассылка"
        verbose_name_plural = "Рассылки"
        ordering = ["status"]
        permissions = [
            ("can_complete_mailing", "Может завершать рассылки"),
        ]

    def __str__(self):
        return f"Рассылка #{self.id}"

    def clean(self):
        now = timezone.now()
        if self.start_datetime and self.start_datetime < now:
            raise ValidationError(
                {"start_datetime": "Начало рассылки не может быть в прошлом."}
            )
        if (
            self.start_datetime
            and self.end_datetime
            and self.start_datetime >= self.end_datetime
        ):
            raise ValidationError(
                {"end_datetime": "Начало рассылки должно быть раньше окончания."}
            )

    def update_status(self, save=True):
        now = timezone.now()
        if self.status == "Завершена":
            return
        if now < self.start_datetime:
            new_status = "Создана"
        elif self.start_datetime <= now <= self.end_datetime:
            new_status = "Запущена"
        else:
            new_status = "Завершена"
        if self.status != new_status:
            self.status = new_status
            if save:
                self.save(update_fields=["status"])


class MailingAttempt(models.Model):
    mailing = models.ForeignKey(
        "Mailing",
        on_delete=models.CASCADE,
        related_name="attempts",
        verbose_name="Рассылка",
    )
    status = models.CharField(max_length=10, verbose_name="Статус")
    server_response = models.TextField(
        blank=True, null=True, verbose_name="Ответ почтового сервера"
    )
    timestamp = models.DateTimeField(
        default=timezone.now, verbose_name="Дата и время попытки"
    )

    class Meta:
        verbose_name = "Попытка рассылки"
        verbose_name_plural = "Попытки рассылок"
        ordering = ["-timestamp"]

    def __str__(self):
        return f"Попытка #{self.id} - {self.mailing} ({self.status})"
