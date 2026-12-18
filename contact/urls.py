from django.urls import path
from . import views


urlpatterns = [
    path('', views.contact, name='contact'),
    path(
        'management/',
        views.manage_contact_messages,
        name='manage_contact_messages'
    ),
    path(
        'management/<int:message_id>/status/',
        views.update_contact_message_status,
        name='update_contact_message_status'
    ),
    path(
        'management/<int:message_id>/reply/',
        views.reply_to_contact_message,
        name='reply_to_contact_message'
    ),
    path(
        'management/<int:message_id>/delete/',
        views.delete_contact_message,
        name='delete_contact_message'
    ),
]