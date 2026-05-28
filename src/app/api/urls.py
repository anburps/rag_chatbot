from django.urls import path
from app.api.views import ChatAPI

urlpatterns = [
    path("chat/", ChatAPI.as_view()),
]