from django.contrib import admin
from .models import myproject
from .models import myproject, guestbook

admin.site.register(myproject)
admin.site.register(guestbook)