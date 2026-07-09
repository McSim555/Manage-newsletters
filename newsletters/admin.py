from django.contrib import admin
from newsletters.models import Recipient, Message, Mailing, MailingAttempt


@admin.register(Recipient)
class RecipientAdmin(admin.ModelAdmin):
    list_display = ("full_name", "e_mail", "comment")
    list_filter = ("full_name", "e_mail")
    search_fields = ("full_name", "e_mail")


@admin.register(Message)
class MessageAdmin(admin.ModelAdmin):
    list_display = ("subject", "text")
    list_filter = ("subject",)
    search_fields = ("subject", "text")


@admin.register(Mailing)
class MailingAdmin(admin.ModelAdmin):
    list_display = ("id", "start_datetime", "end_datetime", "status", "message")
    list_filter = ("message", "status", "message", "recipients")
    search_fields = ("start_datetime", "end_datetime", "message", "recipients")


@admin.register(MailingAttempt)
class MailingAttemptAdmin(admin.ModelAdmin):
    list_display = ('mailing', 'status', 'timestamp')
    list_filter = ('status', 'mailing')
    search_fields = ('server_response',)
    readonly_fields = ('timestamp',)

