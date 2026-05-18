from django.shortcuts import render
from .models import Game
from django.views.generic import TemplateView

class HomeView(TemplateView):
    #template_name = 'home.html'/

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)

        context['game'] = Game.objects.filter(is_active=True).first()
        return context