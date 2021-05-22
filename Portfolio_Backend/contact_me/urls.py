from .views import *
from django.urls import path

urlpatterns = [
    path('send_message/', ViewerPostView.as_view()),
    path('counter/', ViewerCounterView.as_view()),
]
