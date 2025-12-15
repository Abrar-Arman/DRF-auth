from django.urls import path
from . import views
urlpatterns = [
    path('register/', views.CreateUser.as_view(), name='register'),
    path('logout/', views.LogoutUser.as_view(), name='logout'),
    path('login/',views.EmailLoginView.as_view(),name='login')
]
