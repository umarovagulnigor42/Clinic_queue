from django.urls import path
from main.views import auth_form , views , add_views, delete_update_views
urlpatterns =[
    path("", auth_form.login_view),
    path("register/", auth_form.register_view),
    path("logout/", auth_form.logout_view),
    path('home/', views.home),
    path('doctor/', views.doctor_page),
    path('admin_page/', views.admin_page),
    path('add_doctor/', add_views.add_doctor),
    path('add_service/', add_views.add_service),
    path('services/', views.services),
    path("doctors_list/<int:service_id>", views.doctors_by_filter),
    path("doctors/list", views.doctors_list),
    path("doctor/update/<int:doctor_id>", delete_update_views.update_doctor),
    path("doctor/delete/<int:doctor_id>", delete_update_views.delete_doctor),
    path("service/update/<int:service_id>", delete_update_views.update_service),
    path("service/delete/<int:service_id>", delete_update_views.delete_service),
    path("service/list/", views.services_list),
    path("take_queue/<int:doctor_id>/", views.take_queue),
    path("my_queues/",views.my_queues,),
    path("total_queues/", views.total_queues),
    path("accept_patient/<int:queue_id>/", views.accept_patient, name="accept_patient")
]