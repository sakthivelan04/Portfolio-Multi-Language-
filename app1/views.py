from django.shortcuts import render
from django.utils.translation import gettext as _


def home(request):
    context = {
        'welcome': _("Welcome to My Portfolio"),
        'description': _("I am a passionate developer specializing in Django, frontend technologies, and building multilingual web applications."),
        'projects': [
            _("Personal Website"),
            _("Spotify Clone"),
            _("Text Translator App"),
        ],
        'contact': _("Email me at"),
    }
    return render(request, 'app1/index.html', context)
