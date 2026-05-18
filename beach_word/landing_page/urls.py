from django.urls import path
import views

app_name = 'landing_page'
urlpatterns = [
    path('beach word', views.home, name='landing page')
]