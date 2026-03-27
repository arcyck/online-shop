from django.urls import path
from rest_framework.urlpatterns import format_suffix_patterns
from users import views

urlpatterns = [
    path('api/user/register/',views.UserRegistration.as_view(), name='user-registration'),
]

urlpatterns = format_suffix_patterns(urlpatterns)