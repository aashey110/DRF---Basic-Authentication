from django.urls import path
from .views import SecretView

urlpatterns = [
    path('secret/', SecretView.as_view())
]
