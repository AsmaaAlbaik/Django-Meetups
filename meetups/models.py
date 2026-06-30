from django.db import models

# Create your models here.


class Location(models.Model):
    name = models.CharField(max_length=200)
    address = models.CharField(max_length=200)

    def __str__(self):
        return f"{self.name} - {self.address}"

class Participant(models.Model):
    email = models.EmailField(unique=True)

    def __str__(self):
        return f"{self.email}"


class Meetup(models.Model):
    title = models.CharField(max_length=200)
    slug = models.SlugField(unique=True)
    description = models.TextField()
    location = models.ForeignKey(Location, on_delete=models.CASCADE)
    organizer_email = models.EmailField()
    image = models.ImageField(upload_to="images")
    date = models.DateField()
    participants = models.ManyToManyField(Participant, blank=True, null=True)
    objects = models.Manager()

    def __str__(self):
        return f"{self.title} - {self.slug}"
