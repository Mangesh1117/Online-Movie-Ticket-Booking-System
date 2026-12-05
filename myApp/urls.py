from django.urls import path,include

from .views import *

urlpatterns = [
    path("",home_view),
    path("signin/",signup_view),
    path("booking/<int:id>",book_view),
    path("movies/",movies_view),
    path("comming/",comming_view)
]