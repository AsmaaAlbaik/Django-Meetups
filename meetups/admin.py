from django.contrib import admin


from .models import Meetup, Location, Participant

class MeetupAdmin(admin.ModelAdmin):
    list_display = ("title", "date", "location", "slug")
    list_filter = ("date", "location")
    search_fields = ("title", "location__name")
    prepopulated_fields = {"slug": ("title",)}


class ParticipantAdmin(admin.ModelAdmin):
    list_display = ("email",)
    search_fields = ("email",)

class LocationAdmin(admin.ModelAdmin):
    list_display = ("name", "address")
    list_filter = ("name", "address")
    search_fields = ("name", "address")

admin.site.register(Meetup, MeetupAdmin)
admin.site.register(Location, LocationAdmin)
admin.site.register(Participant, ParticipantAdmin)