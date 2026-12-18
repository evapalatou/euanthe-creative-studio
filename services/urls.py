from django.urls import path
from . import views


urlpatterns = [
    path('', views.all_services, name='services'),
    path('management/', views.service_management, name='service_management'),
    path('add/', views.add_service, name='add_service'),
    path(
        'edit/<int:service_id>/',
        views.edit_service,
        name='edit_service'
    ),
    path(
        'delete/<int:service_id>/',
        views.delete_service,
        name='delete_service'
    ),
    path('my-enquiries/', views.my_enquiries, name='my_enquiries'),
    path(
        'my-enquiries/edit/<int:enquiry_id>/',
        views.edit_enquiry,
        name='edit_enquiry'
    ),
    path(
        'my-enquiries/withdraw/<int:enquiry_id>/',
        views.withdraw_enquiry,
        name='withdraw_enquiry'
    ),
    path(
        'my-enquiries/download/<int:enquiry_id>/',
        views.download_completed_work,
        name='download_completed_work'
    ),
    path('manage-enquiries/', views.manage_enquiries, name='manage_enquiries'),
    path(
        'manage-enquiries/<int:enquiry_id>/',
        views.manage_enquiry_detail,
        name='manage_enquiry_detail'
    ),
    path(
        'payment/<int:enquiry_id>/',
        views.service_payment,
        name='service_payment'
    ),
    path('<int:service_id>/', views.service_detail, name='service_detail'),
]
