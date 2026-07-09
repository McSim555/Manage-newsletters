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

    class Meta:
        verbose_name = "Сообщение"
        verbose_name_plural = "Сообщения"
        ordering = ["subject"]

    def __str__(self):
        return self.subject


class Mailing(models.Model):
    STATUS_CHOICES = (
        ('created', 'Создана'),
        ('started', 'Запущена'),
        ('completed', 'Завершена'),
    )

    start_datetime = models.DateTimeField()
    end_datetime = models.DateTimeField()
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='created')
    message = models.ForeignKey(Message, on_delete=models.CASCADE, related_name='mailings')
    recipients = models.ManyToManyField(Recipient, related_name='mailings')

    def __str__(self):
        return f"Рассылка #{self.id}"

    # def update_status(self, save=True):
    #     """Обновляет статус на основе текущего времени и дат."""
    #     now = timezone.now()
    #     if self.status == 'completed':
    #         return  # если уже завершена, не меняем
    #     if now < self.start_datetime:
    #         new_status = 'created'
    #     elif self.start_datetime <= now <= self.end_datetime:
    #         new_status = 'started'
    #     else:  # now > end_datetime
    #         new_status = 'completed'
    #     if self.status != new_status:
    #         self.status = new_status
    #         if save:
    #             self.save(update_fields=['status'])

