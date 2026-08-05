from django.contrib import messages
from django.contrib.auth.mixins import PermissionRequiredMixin
from django.core.mail import send_mail
from django.shortcuts import get_object_or_404, redirect
from django.urls import reverse_lazy, reverse
from django.views import View
from django.views.generic import CreateView, ListView

from config.settings import EMAIL_HOST_USER
from users.forms import UserRegisterForm
from users.models import User
import secrets

from users.services import get_user_list_from_cache


class UserCreateView(CreateView):
    model = User
    form_class = UserRegisterForm
    success_url = reverse_lazy("users:login")

    def form_valid(self, form):
        user = form.save()
        user.is_active = False
        token = secrets.token_hex(16)
        user.token = token
        user.save()
        host = self.request.get_host()
        url = f"http://{host}/users/email-confirm/{token}/"
        send_mail(
            subject="Подтверждение почты",
            message=f"Привет! Для подтверждения почты нужно перейти по ссылке: {url}",
            from_email=EMAIL_HOST_USER,
            recipient_list=[user.email],
        )
        return super().form_valid(form)


def email_verification(request, token):
    user = get_object_or_404(User, token=token)
    user.is_active = True
    user.save()
    return redirect(reverse("users:login"))


class UserBlockView(PermissionRequiredMixin, View):
    permission_required = "users.can_block_user"
    raise_exception = True

    def post(self, request, pk):
        user = get_object_or_404(User, pk=pk)
        user.is_active = not user.is_active
        user.save()
        status = "заблокирован" if not user.is_active else "разблокирован"
        messages.success(request, f"Пользователь {user.username} {status}.")
        return redirect("users:user_list")


class UserListView(PermissionRequiredMixin, ListView):
    model = User
    template_name = "user_list.html"
    context_object_name = "user_list"
    permission_required = "users.can_block_user"
    raise_exception = True

    def get_queryset(self):
        qs = get_user_list_from_cache()
        return qs.filter
