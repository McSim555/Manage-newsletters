from django.urls import reverse_lazy, reverse
from django.views.generic import ListView, CreateView, DetailView, UpdateView, DeleteView, TemplateView
from .models import Recipient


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




