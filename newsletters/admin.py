from django.contrib import admin
from newsletters.models import Recipient


@admin.register(Recipient)
class RecipientAdmin(admin.ModelAdmin):
    list_display = ("full_name", "e_mail", "comment")
    list_filter = ("full_name", "e_mail")
    search_fields = ("full_name", "e_mail")
