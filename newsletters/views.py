from smtplib import SMTPException

from django.conf import settings
from django.contrib import messages
from django.contrib.auth.mixins import LoginRequiredMixin, PermissionRequiredMixin
from django.core.mail import send_mail
from django.db.models import Count, Q
from django.shortcuts import get_object_or_404, redirect
from django.template.context_processors import request
from django.urls import reverse_lazy, reverse
from django.views import View
from django.views.generic import ListView, CreateView, DetailView, UpdateView, DeleteView, TemplateView
from .models import Recipient, Message, Mailing, MailingAttempt


class RecipientListView(LoginRequiredMixin, ListView):
    model = Recipient
    template_name = 'recipient_list.html'
    context_object_name = 'recipient_list'

    # def get_queryset(self):
    #     return super().get_queryset().filter(owner=self.request.user)

    def get_queryset(self):
        qs = super().get_queryset()
        if self.request.user.has_perm('newsletters.view_recipient'):
            return qs
        return qs.filter(owner=self.request.user)


class RecipientCreateView(LoginRequiredMixin, CreateView):
    model = Recipient
    fields = ['full_name', 'e_mail', 'comment']
    template_name = 'recipient_form.html'
    success_url = reverse_lazy('newsletters:recipient_list')

    def form_valid(self, form):
        form.instance.owner = self.request.user
        return super().form_valid(form)


class RecipientDetailView(LoginRequiredMixin, DetailView):
    model = Recipient
    template_name = 'recipient_detail.html'
    context_object_name = 'recipient'

    # def get_queryset(self):
    #     return super().get_queryset().filter(owner=self.request.user)
    def get_queryset(self):
        qs = super().get_queryset()
        if self.request.user.has_perm('newsletters.view_recipient'):
            return qs
        return qs.filter(owner=self.request.user)


class RecipientUpdateView(LoginRequiredMixin, UpdateView):
    model = Recipient
    fields = ['full_name', 'e_mail', 'comment']
    template_name = 'recipient_form.html'

    def get_queryset(self):
        return super().get_queryset().filter(owner=self.request.user)

    def get_success_url(self):
        return reverse('newsletters:recipient_detail', kwargs={'pk': self.object.pk})


class RecipientDeleteView(LoginRequiredMixin, DeleteView):
    model = Recipient
    template_name = 'recipient_confirm_delete.html'
    context_object_name = 'recipient'
    success_url = reverse_lazy('newsletters:recipient_list')

    def get_queryset(self):
        return super().get_queryset().filter(owner=self.request.user)


class HomeView(TemplateView):
    template_name = 'home.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['total_mailings'] = Mailing.objects.count()
        context['active_mailings'] = Mailing.objects.filter(status='Запущена').count()
        context['unique_recipients'] = Recipient.objects.count()
        return context


class MessageListView(LoginRequiredMixin, ListView):
    model = Message
    template_name = 'message_list.html'
    context_object_name = 'message_list'

    def get_queryset(self):
        return super().get_queryset().filter(owner=self.request.user)


class MessageCreateView(LoginRequiredMixin, CreateView):
    model = Message
    fields = ['subject', 'text']
    template_name = 'message_form.html'
    success_url = reverse_lazy('newsletters:message_list')

    def form_valid(self, form):
        form.instance.owner = self.request.user
        return super().form_valid(form)


class MessageDetailView(LoginRequiredMixin, DetailView):
    model = Message
    template_name = 'message_detail.html'
    context_object_name = 'message'

    def get_queryset(self):
        return super().get_queryset().filter(owner=self.request.user)


class MessageUpdateView(LoginRequiredMixin, UpdateView):
    model = Message
    fields = ['subject', 'text']
    template_name = 'message_form.html'

    def get_queryset(self):
        return super().get_queryset().filter(owner=self.request.user)

    def get_success_url(self):
        return reverse('newsletters:message_detail', kwargs={'pk': self.object.pk})


class MessageDeleteView(LoginRequiredMixin, DeleteView):
    model = Message
    template_name = 'message_confirm_delete.html'
    context_object_name = 'message'
    success_url = reverse_lazy('newsletters:message_list')

    def get_queryset(self):
        return super().get_queryset().filter(owner=self.request.user)


class MailingListView(LoginRequiredMixin, ListView):
    model = Mailing
    template_name = 'mailing_list.html'
    context_object_name = 'mailing_list'

    # def get_queryset(self):
    #     qs = super().get_queryset().filter(owner=self.request.user)
    #     for mailing in qs:
    #         mailing.update_status(save=True)
    #     return qs

    def get_queryset(self):
        qs = super().get_queryset()
        if self.request.user.has_perm('newsletters.view_mailing') or self.request.user.has_perm('newsletters.view_mailing'):
            return qs
        return qs.filter(owner=self.request.user)


class MailingCreateView(LoginRequiredMixin, CreateView):
    model = Mailing
    fields = ["start_datetime", "end_datetime", "message", "recipients"]
    template_name = 'mailing_form.html'
    success_url = reverse_lazy('newsletters:mailing_list')

    def form_valid(self, form):
        form.instance.owner = self.request.user
        return super().form_valid(form)


class MailingDetailView(LoginRequiredMixin, DetailView):
    model = Mailing
    template_name = 'mailing_detail.html'
    context_object_name = 'mailing'

    def get_queryset(self):
        qs = super().get_queryset()
        if not self.request.user.has_perm('newsletters.can_complete_mailing'):
            qs = qs.filter(owner=self.request.user)
        return qs

    def get_object(self, queryset=None):
        obj = super().get_object(queryset)
        obj.update_status(save=True)
        return obj


class MailingUpdateView(LoginRequiredMixin, UpdateView):
    model = Mailing
    fields = ["start_datetime", "end_datetime", "message", "recipients"]
    template_name = 'mailing_form.html'

    def get_queryset(self):
        return super().get_queryset().filter(owner=self.request.user)

    def get_success_url(self):
        return reverse('newsletters:mailing_attempt_list')


class MailingDeleteView(LoginRequiredMixin, DeleteView):
    model = Mailing
    template_name = 'mailing_confirm_delete.html'
    context_object_name = 'mailing'
    success_url = reverse_lazy('newsletters:mailing_list')

    def get_queryset(self):
        return super().get_queryset().filter(owner=self.request.user)


def send_mailing(mailing):
    """Отправляет письма всем получателям рассылки, создаёт записи попыток."""
    recipients = mailing.recipients.all()
    if not recipients:
        return 0, 0

    success_count = 0
    fail_count = 0

    for recipient in recipients:
        try:
            send_mail(
                subject=mailing.message.subject,
                message=mailing.message.text,
                from_email=settings.DEFAULT_FROM_EMAIL,
                recipient_list=[recipient.e_mail],
                fail_silently=False,
            )
            status = 'Успешно'
            response = ''
        except SMTPException as e:
            status = 'Ошибка'
            response = str(e)
        except Exception as e:
            status = 'Ошибка'
            response = str(e)

        MailingAttempt.objects.create(
            mailing=mailing,
            status=status,
            server_response=response,
        )

        if status == 'Успешно':
            success_count += 1
        else:
            fail_count += 1

    return success_count, fail_count

class MailingSendView(LoginRequiredMixin, View):
    def post(self, request, pk):
        mailing = get_object_or_404(Mailing, pk=pk)

        if mailing.status == 'Завершена':
            messages.error(request, "Эта рассылка уже завершена.")
            return redirect('newsletters:mailing_detail', pk=pk)

        if mailing.status != 'Запущена':
            mailing.status = 'Запущена'
            mailing.save(update_fields=['status'])

        success_count, fail_count = send_mailing(mailing)

        mailing.update_status(save=True)

        messages.success(
            request,
            f"Рассылка #{mailing.id} завершена. Успешно: {success_count}, неудачно: {fail_count}."
        )
        return redirect('newsletters:mailing_attempt_list')


class MailingAttemptListView(LoginRequiredMixin, ListView):
    model = MailingAttempt
    template_name = 'mailing_attempt_list.html'
    context_object_name = 'mailing_attempt_list'


class MailingAttemptDeleteView(LoginRequiredMixin, DeleteView):
    model = MailingAttempt
    template_name = 'mailing_attempt_confirm_delete.html'
    context_object_name = 'mailing'
    success_url = reverse_lazy('newsletters:mailing_attempt_list')


class DashboardView(LoginRequiredMixin, TemplateView):
    template_name = 'reporting.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        user = self.request.user
        user_mailings = Mailing.objects.filter(owner=user)

        stats = MailingAttempt.objects.filter(
            mailing__in=user_mailings
        ).aggregate(
            total_success=Count('id', filter=Q(status='Успешно')),
            total_fail=Count('id', filter=Q(status='Ошибка')),
        )

        context.update({
            'total_success': stats.get('total_success', 0),
            'total_fail': stats.get('total_fail', 0),
            'total_attempts': stats.get('total_success', 0) + stats.get('total_fail', 0),
            'mailings_count': user_mailings.count(),
            'active_mailings': user_mailings.filter(status='Запущена').count(),
            'unique_recipients': Recipient.objects.filter(
                mailings__in=user_mailings
            ).distinct().count(),
        })
        return context

class MailingCompleteView(LoginRequiredMixin, PermissionRequiredMixin, View):
    permission_required = 'newsletters.can_complete_mailing'
    raise_exception = True

    def post(self, request, pk):
        mailing = get_object_or_404(Mailing, pk=pk)
        if mailing.status != 'Завершена':
            mailing.status = 'Завершена'
            mailing.save(update_fields=['status'])
            messages.success(request, f'Рассылка #{mailing.id} завершена.')
        else:
            messages.warning(request, 'Рассылка уже завершена.')
        return redirect('newsletters:mailing_list')











