from django.shortcuts import render, redirect

from .models import Meetup, Participant
from .forms import RegistrationForm

def index(request):
    meetups = Meetup.objects.all()
    return render(request, "meetups/index.html", {
        "show_meetups": True,
        "meetups": meetups,
    })


def meetup_details(request, meetup_slug):
    try:
        meetup = Meetup.objects.get(slug=meetup_slug)
        if request.method == "GET":
            form = RegistrationForm()
        else:
            form = RegistrationForm(request.POST)
            if form.is_valid():
                # participant = form.save()
                user_email = form.cleaned_data["email"]
                participant, _ = Participant.objects.get_or_create(email=user_email)
                meetup.participants.add(participant)
                return redirect("registration-success", meetup_slug=meetup_slug)

        return render(request, "meetups/meetup-details.html", {
            "meetup_not_found": False,
            "meetup_title": meetup.title,
            "meetup_image": meetup.image.url,
            "meetup_description": meetup.description,
            "meetup_location": meetup.location.name,
            "meetup_address": meetup.location.address,
            "meetup_organizer_email": meetup.organizer_email,
            "meetup_slug": meetup.slug,
            "form": form,
        })            
    except Exception as e:
        return render(request, "meetups/meetup-details.html", {
            "meetup_not_found": True,
        })



def registration_success(request, meetup_slug):
    meetup = Meetup.objects.get(slug=meetup_slug)
    return render(request, "meetups/registration-success.html", {
        "organizer_email": meetup.organizer_email,
    })