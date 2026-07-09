from smtplib import SMTPException

from django.conf import settings
from django.contrib import messages
from django.core.mail import send_mail
from django.shortcuts import get_object_or_404, redirect
from django.urls import reverse_lazy, reverse
from django.views import View
from django.views.generic import ListView, CreateView, DetailView, UpdateView, DeleteView, TemplateView
from .models import Recipient, Message, Mailing, MailingAttempt


class RecipientListView(ListView):
    model = Recipient
    template_name = 'recipient_list.html'
    context_object_name = 'recipient_list'


class RecipientCreateView(CreateView):
    model = Recipient
    fields = ['full_name', 'e_mail', 'comment']
    template_name = 'recipient_form.html'
    success_url = reverse_lazy('newsletters:recipient_list')


class RecipientDetailView(DetailView):
    model = Recipient
    template_name = 'recipient_detail.html'
    context_object_name = 'recipient'


class RecipientUpdateView(UpdateView):
    model = Recipient
    fields = ['full_name', 'e_mail', 'comment']
    template_name = 'recipient_form.html'

    def get_success_url(self):
        return reverse('newsletters:recipient_detail', kwargs={'pk': self.object.pk})


class RecipientDeleteView(DeleteView):
    model = Recipient
    template_name = 'recipient_confirm_delete.html'
    context_object_name = 'recipient'
    success_url = reverse_lazy('newsletters:recipient_list')


class HomeView(TemplateView):
    template_name = 'home.html'


class MessageListView(ListView):
    model = Message
    template_name = 'message_list.html'
    context_object_name = 'message_list'


class MessageCreateView(CreateView):
    model = Message
    fields = ['subject', 'text']
    template_name = 'message_form.html'
    success_url = reverse_lazy('newsletters:message_list')


class MessageDetailView(DetailView):
    model = Message
    template_name = 'message_detail.html'
    context_object_name = 'message'


class MessageUpdateView(UpdateView):
    model = Message
    fields = ['subject', 'text']
    template_name = 'message_form.html'

    def get_success_url(self):
        return reverse('newsletters:message_detail', kwargs={'pk': self.object.pk})


class MessageDeleteView(DeleteView):
    model = Message
    template_name = 'message_confirm_delete.html'
    context_object_name = 'message'
    success_url = reverse_lazy('newsletters:message_list')


class MailingListView(ListView):
    model = Mailing
    template_name = 'mailing_list.html'
    context_object_name = 'mailing_list'


class MailingCreateView(CreateView):
    model = Mailing
    fields = ["start_datetime", "end_datetime", "message", "recipients"]
    template_name = 'mailing_form.html'
    success_url = reverse_lazy('newsletters:mailing_list')


class MailingDetailView(DetailView):
    model = Mailing
    template_name = 'mailing_detail.html'
    context_object_name = 'mailing'


class MailingUpdateView(UpdateView):
    model = Mailing
    fields = ["start_datetime", "end_datetime", "message", "recipients"]
    template_name = 'mailing_form.html'

    def get_success_url(self):
        return reverse('newsletters:mailing_detail', kwargs={'pk': self.object.pk})


class MailingDeleteView(DeleteView):
    model = Mailing
    template_name = 'mailing_confirm_delete.html'
    context_object_name = 'mailing'
    success_url = reverse_lazy('newsletters:mailing_list')


class MailingSendView(View):
    def post(self, request, pk):
        mailing = get_object_or_404(Mailing, pk=pk)

        if mailing.status == 'completed':
            messages.error(request, "Эта рассылка уже завершена.")
            return redirect('newsletters:mailing_detail', pk=pk)

        if mailing.status != 'started':
            mailing.status = 'started'
            mailing.save(update_fields=['status'])

        recipients = mailing.recipients.all()
        if not recipients:
            messages.warning(request, "У рассылки нет получателей.")
            return redirect('newsletters:mailing_detail', pk=pk)

        success_count = 0
        fail_count = 0

        for recipient in recipients:
            try:
                send_mail(
                    subject=mailing.message.subject,
                    message=mailing.message.text,
                    from_email=settings.DEFAULT_FROM_EMAIL,
                    recipient_list=[recipient.e_mail],
                    fail_silently=False,  # чтобы исключения не подавлялись
                )
                status = 'success'
                response = ''
            except SMTPException as e:
                status = 'failed'
                response = str(e)
            except Exception as e:
                status = 'failed'
                response = str(e)

            MailingAttempt.objects.create(
                mailing=mailing,
                recipient=recipient,
                status=status,
                server_response=response,
            )

            if status == 'success':
                success_count += 1
            else:
                fail_count += 1

        mailing.update_status(save=True)

        messages.success(
            request,
            f"Рассылка #{mailing.id} завершена. Успешно: {success_count}, неудачно: {fail_count}."
        )
        return redirect('newsletters:mailing_detail', pk=pk)





