from django.shortcuts import render, redirect
from django.contrib.auth.hashers import make_password
from main.models import custom as models
from django.contrib.auth.decorators import login_required                                                                                                                                                                                                                                              


@login_required(login_url="/")
def add_service(request):
    if request.POST:
        name = request.POST.get("name")
        models.Service.objects.create(
            name=name,
        )
        return redirect("/admin_page")
    return render(request, "add_service.html")

@login_required(login_url="/")
def add_doctor(request):
    services_list = models.Service.objects.all()
    if request.method == "POST":
        f_name = request.POST.get("f_name")
        username = request.POST.get("username")
        password = request.POST.get("password")
        service_id = request.POST.get("service")
        experience = request.POST.get("experience")

    
        new_user = models.CustomUser.objects.create(
            username=username,
            password=make_password(password),
            role='doctor',
        )


        models.Doctor.objects.create(
            user=new_user, 
            f_name=f_name,
            service_id=service_id,
            experience=experience
        )

        return redirect("/admin_page")
        
    context = {
        "services_list": services_list
    }
    return render(request, "add_doctor.html", context)

