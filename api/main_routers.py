from django.urls import path , include

urlpatterns =[
    path("", include("api.urls.doctor")),
    path("", include("api.urls.service")),
    path("", include("api.urls.queue"))
]