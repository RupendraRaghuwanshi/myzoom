from django.shortcuts import render

# Create your views here.
def call(request, room):
    return render(request, 'call.html', {'room': room})
