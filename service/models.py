from django.db import models


class ServiceCategory(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField()

    def __str__(self):
        return self.title


class Mechanic(models.Model):
    full_name = models.CharField(max_length=200)
    experience_year = models.IntegerField()
    phone = models.CharField(max_length=20)
    photo = models.ImageField(upload_to='mechanics/', blank=True, null=True)
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return self.full_name


class Service(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField()
    price = models.FloatField()
    duration = models.IntegerField()  
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    is_available = models.BooleanField(default=True)

    category = models.ForeignKey(ServiceCategory, on_delete=models.CASCADE)
    mechanic = models.ForeignKey(Mechanic, on_delete=models.CASCADE)

    def __str__(self):
        return self.title

