from django.urls import path


import api.views.doctor as views

urlpatterns = [
    path("doctors", views.DoctorListView.as_view()),
    path("doctors/", views.DoctorCreateView.as_view()),
    path("doctors/<int:pk>", views.DoctorRetrieveView.as_view()),
    path("doctors/<int:pk>/", views.DoctorUpdateView.as_view()),
    path("doctors/delete/<int:pk>/", views.DoctorDeleteView.as_view()),
]