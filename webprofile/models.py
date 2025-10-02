from django.db import models

class myproject(models.Model):
    title = models.CharField(max_length=100)
    description = models.TextField()
    date = models.DateField()
    image = models.ImageField(upload_to='Images/', blank=True, null=True)

    def __str__(self):
        return self.title
    
class guestbook(models.Model):
    name = models.CharField(max_length=100)
    address = models.CharField(max_length=255)
    message = models.TextField()
    date_created = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.name} - {self.date_created.strftime('%Y-%m-%d')}"
