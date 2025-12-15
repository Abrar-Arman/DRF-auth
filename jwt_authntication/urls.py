from django.urls import path
from .views import EmailTokenObtainPairView

urlpatterns = [
   path('login/',EmailTokenObtainPairView.as_view(),name='jwt-login')
]