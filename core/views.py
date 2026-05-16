from django.shortcuts import render
from django.http import HttpRequest, HttpResponse, HttpResponseNotAllowed
from .forms import EmailForm, EventForm
from django.forms import formset_factory

# # Create your views here.

EmailFormSet = formset_factory(EmailForm, extra=1)

def show_event_register(request: HttpRequest) -> HttpResponse:
    if request.method == "GET":
        event_form = EventForm()
        email_formset = EmailFormSet()
        
        return render(request, 'event_form.html', {
            'event_form': event_form,
            'email_formset': email_formset
        })
    return HttpResponseNotAllowed(['GET'])


def post_event_register(request: HttpRequest) -> HttpResponse:
    if request.method == "POST":
        event_form = EventForm(request.POST)
        email_formset = EmailFormSet(request.POST)

        if event_form.is_valid() and email_formset.is_valid():
            title = event_form.cleaned_data.get('title_form')
            date = event_form.cleaned_data.get('date_form')
            
            emails = [
                form.cleaned_data.get('email') 
                for form in email_formset 
                if form.cleaned_data.get('email')
            ]

            context = {
                'title': title,
                'date': date,
                'emails': emails
            }
            return render(request, 'event_success.html', context)
            
        return render(request, 'event_form.html', {
            'event_form': event_form,
            'email_formset': email_formset
        })
        
    return HttpResponseNotAllowed(['POST'])
