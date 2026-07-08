from django.urls import path
from newsletters.apps import NewslettersConfig
from .views import RecipientListView, RecipientCreateView, RecipientDetailView, RecipientUpdateView, \
    RecipientDeleteView, HomeView

app_name = NewslettersConfig.name

urlpatterns = [
    path("", HomeView.as_view(), name="home"),
    path("recipient/list/", RecipientListView.as_view(), name="recipient_list"),
    path("recipient/create/", RecipientCreateView.as_view(), name="recipient_create"),
    path("recipient/<int:pk>/", RecipientDetailView.as_view(), name="recipient_detail"),
    path("recipient/<int:pk>/update/", RecipientUpdateView.as_view(), name="recipient_update"),
    path('recipient/<int:pk>/delete/', RecipientDeleteView.as_view(), name='recipient_delete'),
]