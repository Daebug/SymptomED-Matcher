from django.shortcuts import render
from .forms import SymptomForm

def symptom_checker(request):
    form = SymptomForm()
    context = {'form': form}
    return render(request, 'symptomedmatcher/form.html', context)
