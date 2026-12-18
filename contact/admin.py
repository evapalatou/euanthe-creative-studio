from django.contrib import admin
from .models import ContactMessage, ContactReply


admin.site.register(ContactMessage)
admin.site.register(ContactReply)
