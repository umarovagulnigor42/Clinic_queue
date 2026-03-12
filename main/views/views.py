from django.shortcuts import redirect , render, get_object_or_404
from main.models import custom as models
from django.utils import timezone
from django.contrib.auth.decorators import login_required                                                                                                                                                                                                                                              

@login_required(login_url="/")
def home(request):
    queues=models.Queue.objects.filter(status="waiting")
    context ={
        'queues':queues,
    }
    return render(request, "client_page.html",context )

@login_required(login_url="/")
def my_queues(request):
    user_queues = models.Queue.objects.filter(client=request.user).order_by('-created_at')
    context={
        'user_queues': user_queues
    }
    return render(request, "my_queues.html", context)

@login_required(login_url="/")
def doctor_page(request):
    if request.user.role != "doctor":
        return redirect("/")
    
    doctor = models.Doctor.objects.filter(user=request.user).last()
    queues = models.Queue.objects.filter(doctor=doctor, status='waiting').order_by('number')
    
    context = {
        'doctor': doctor,
        'queues': queues
    }
    return render(request, "doctor_page.html", context)


@login_required(login_url="/")
def admin_page(request):
    if request.user.role !="admin":
        return redirect("/")
    doctors = models.Doctor.objects.all()
    services = models.Service.objects.all()
    queue = models.Queue.objects.filter(status="waiting")
    context = {
        "doctors":doctors,
        "services":services,
        'queue': queue
    }
    return render(request, "admin_page.html",context)

@login_required(login_url="/")
def services(request):
    services_list = models.Service.objects.all()
    context = {
        "services_list": services_list
    }
    return render(request, "services.html", context)

@login_required(login_url="/")
def doctors_by_filter(request, service_id):
    doctors= models.Doctor.objects.filter(service_id=service_id)
    context = {
        'doctors': doctors,

    }
    return render(request, 'filter_doctors.html', context)

@login_required(login_url="/")
def doctors_list(request):
    doctors_list = models.Doctor.objects.all()
    return render(request, "doctors_list.html", {'doctors_list':doctors_list})

@login_required(login_url="/")
def services_list(request):
    services_list = models.Service.objects.all()
    return render(request, "service_list.html", {"services_list":services_list})

@login_required(login_url="/")
def take_queue(request, doctor_id):
    doctor = get_object_or_404(models.Doctor, id=doctor_id)
    today = timezone.now().date()
    

    count = models.Queue.objects.filter(doctor=doctor, created_at__date=today).count()
    
    queue = models.Queue.objects.create(
        doctor=doctor,
        client=request.user,
        number=count + 1,
        status='waiting'
    )
    
    current_patient = models.Queue.objects.filter(
        doctor=doctor, 
        status='done', 
        created_at__date=today
    ).last()
    
    current_number = current_patient.number if current_patient else 0

    return render(request, 'take_queue.html', {
        'queue': queue,
        'current_number': current_number
    })

def total_queues(request):
    queus=models.Queue.objects.filter(status="waiting")
    return render(request, "total_queues.html", {'queues':queus})
 
@login_required(login_url="/")
def accept_patient(request, queue_id):
    patient_queue = get_object_or_404(models.Queue, id=queue_id)
    patient_queue.status = 'done'
    patient_queue.save()
    return redirect('/doctor/') 