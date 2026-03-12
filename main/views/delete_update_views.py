from django.shortcuts import render , redirect, get_object_or_404
from django.contrib.auth.decorators import login_required                                                                                                                                                                                                                                              

from main.models import custom as models
import main.forms as forms

@login_required(login_url="/")
def update_doctor(request, doctor_id):
    services_list = models.Service.objects.all()
    instance = get_object_or_404(models.Doctor, pk=doctor_id)
    if request.method == "POST":
        form = forms.DoctorModelForm(request.POST, instance=instance)
        if form.is_valid():
            form.save()
            return redirect("/admin_page")
        else:
            return redirect(f"/doctor/update/{doctor_id}")
    form = forms.DoctorModelForm(instance=instance)
    context = {
        'form':form,
        'doctor':instance,
        'services_list': services_list
    }
    form = forms.DoctorModelForm(instance=instance)
    return render(request, "update_doctor.html", context)

@login_required(login_url="/")
def delete_doctor(request, doctor_id):
    user = get_object_or_404(models.Doctor, id=doctor_id)
    user.delete()
    return redirect("/doctors/list")

@login_required(login_url="/")
def update_service(request, service_id):
    doctor_list = models.CustomUser.objects.all()
    instance = get_object_or_404(models.Service, pk=service_id)
    if request.method == "POST":
        form =forms.ServiceModelForm(request.POST, instance=instance)
        if form.is_valid():
            form.save()
            return redirect("/admin_page")
        else:
            return redirect(f"/service/update/{service_id}")
    form = forms.ServiceModelForm(instance=instance)
    context ={
        'form':form,
        'service':instance,
        'doctors_list':doctor_list
    }
    form = forms.ServiceModelForm(instance=instance)
    return render(request, "update_service.html", context)

@login_required(login_url="/")
def delete_service(request, service_id):
    instance = models.Service.objects.get(id=service_id)
    instance.delete()
    return redirect("/admin_page")
