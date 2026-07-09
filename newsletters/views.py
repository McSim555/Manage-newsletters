from django.urls import reverse_lazy, reverse
from django.views.generic import ListView, CreateView, DetailView, UpdateView, DeleteView, TemplateView
from .models import Recipient, Message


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




