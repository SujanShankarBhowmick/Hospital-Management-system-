from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .models import Doctor

@login_required
def doctor_list(request):
    doctors = Doctor.objects.all()
    return render(request, 'doctors/doctor_list.html', {'doctors': doctors})


@login_required
def add_doctor(request):
    if request.method == "POST":
        Doctor.objects.create(
            name=request.POST['name'],
            specialization=request.POST['specialization']
        )
        return redirect('/doctors/')
    
    return render(request, 'doctors/doctor_form.html')


@login_required
def edit_doctor(request, id):
    doctor = Doctor.objects.get(id=id)

    if request.method == "POST":
        doctor.name = request.POST['name']
        doctor.specialization = request.POST['specialization']
        doctor.save()
        return redirect('/doctors/')

    return render(request, 'doctors/doctor_form.html', {'doctor': doctor})


@login_required
def delete_doctor(request, id):
    doctor = Doctor.objects.get(id=id)
    doctor.delete()
    return redirect('/doctors/')
