from django.shortcuts import render, redirect
from .models import Donor


def index(request):
    return render(request, "donor/index.html")


def register(request):

    if request.method == "POST":
        Donor.objects.create(
            name=request.POST.get('name'),
            age=request.POST.get('age'),
            blood_group=request.POST.get('blood_group'),
            city=request.POST.get('city'),
            phone=request.POST.get('phone')
        )

        return redirect('donors')

    return render(request, "donor/register.html")


def donors(request):

    blood = request.GET.get('blood_group')

    if blood:
        donors = Donor.objects.filter(blood_group__icontains=blood)
    else:
        donors = Donor.objects.all()

    context = {
        "donors": donors
    }

    return render(request, "donor/donors.html", context)