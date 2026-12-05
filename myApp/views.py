from django.shortcuts import render
from django.http import HttpResponseRedirect,HttpResponse
from .models import Movie
from . import forms
from django.shortcuts import get_object_or_404
from django.contrib.auth.decorators import login_required
def home_view(request):
    movie_list = Movie.objects.all()
    return render(request,"myApp/home.html",{"mlist":movie_list})

@login_required
def book_view(request, id):
    movie_details = get_object_or_404(Movie, id=id)

    dictObj = {}
    dictObj['title'] = movie_details.title
    fare = movie_details.fare
    dictObj['remaning_seat'] = movie_details.remaning_seat
    dictObj['fare'] = fare

    if request.method == "POST":
        form = forms.BookingForm(request.POST)

        if form.is_valid():
            number = form.cleaned_data['number_of_ticket']

            total_price = number * fare

            return render(
                request,
                "myApp/payment.html",
                {"number": number, "price": total_price}
            )
    else:
        form = forms.BookingForm()

    dictObj['form'] = form

    return render(request, "myApp/booking.html", dictObj)

@login_required
def signup_view(request):
    form = forms.SignupForm()
    if(request.method == "POST"):
        form = forms.SignupForm(request.POST)
        if(form.is_valid()):
            user = form.save(commit=False)
            user.set_password(form.cleaned_data["password"])
            user.save()
            return HttpResponseRedirect("/accounts/login/")


    return render(request,"myApp/signup.html",{"form":form})

@login_required
def movies_view(request):
    list_movies = Movie.objects.all()
    return render(request,"myApp/movies.html",{"list":list_movies})

@login_required
def comming_view(request):
    return render(request,"myApp/comming.html")