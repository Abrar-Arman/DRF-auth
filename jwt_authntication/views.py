from rest_framework_simplejwt.views import TokenObtainPairView
from rest_framework.response import Response
from .serilizers import EmailTokenObtainPairSerializer

# Create your views here.

class EmailTokenObtainPairView(TokenObtainPairView):
    serializer_class = EmailTokenObtainPairSerializer

 
     