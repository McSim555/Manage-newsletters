from django.urls import path
from django.views.decorators.cache import cache_page

from newsletters.apps import NewslettersConfig
from .views import (
    RecipientListView,
    RecipientCreateView,
    RecipientDetailView,
    RecipientUpdateView,
    RecipientDeleteView,
    HomeView,
    MessageListView,
    MessageCreateView,
    MessageDetailView,
    MessageUpdateView,
    MessageDeleteView,
    MailingListView,
    MailingCreateView,
    MailingDetailView,
    MailingUpdateView,
    MailingDeleteView,
    MailingSendView,
    MailingAttemptListView,
    MailingAttemptDeleteView,
    DashboardView,
    MailingCompleteView,
)

app_name = NewslettersConfig.name


urlpatterns = [
    path("", HomeView.as_view(), name="home"),
    path("recipient/list/", RecipientListView.as_view(), name="recipient_list"),
    path("recipient/create/", RecipientCreateView.as_view(), name="recipient_create"),
    path("recipient/<int:pk>/", RecipientDetailView.as_view(), name="recipient_detail"),
    path(
        "recipient/<int:pk>/update/",
        RecipientUpdateView.as_view(),
        name="recipient_update",
    ),
    path(
        "recipient/<int:pk>/delete/",
        RecipientDeleteView.as_view(),
        name="recipient_delete",
    ),
    path(
        "message/list/", cache_page(10)(MessageListView.as_view()), name="message_list"
    ),
    path("message/create/", MessageCreateView.as_view(), name="message_create"),
    path("message/<int:pk>/", MessageDetailView.as_view(), name="message_detail"),
    path(
        "message/<int:pk>/update/", MessageUpdateView.as_view(), name="message_update"
    ),
    path(
        "message/<int:pk>/delete/", MessageDeleteView.as_view(), name="message_delete"
    ),
    path(
        "mailing/list/", cache_page(10)(MailingListView.as_view()), name="mailing_list"
    ),
    path("mailing/create/", MailingCreateView.as_view(), name="mailing_create"),
    path("mailing/<int:pk>/", MailingDetailView.as_view(), name="mailing_detail"),
    path(
        "mailing/<int:pk>/update/", MailingUpdateView.as_view(), name="mailing_update"
    ),
    path(
        "mailing/<int:pk>/delete/", MailingDeleteView.as_view(), name="mailing_delete"
    ),
    path("mailing/<int:pk>/send/", MailingSendView.as_view(), name="mailing_send"),
    path(
        "mailing_attempt/list/",
        MailingAttemptListView.as_view(),
        name="mailing_attempt_list",
    ),
    path(
        "mailing_attempt/<int:pk>/delete/",
        MailingAttemptDeleteView.as_view(),
        name="mailing_attempt_delete",
    ),
    path("dashboard/", DashboardView.as_view(), name="reporting"),
    path(
        "mailing/<int:pk>/complete/",
        MailingCompleteView.as_view(),
        name="mailing_complete",
    ),
]
