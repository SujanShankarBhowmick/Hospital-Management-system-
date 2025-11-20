from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .models import Patient

@login_required
def patient_list(request):
    patients = Patient.objects.all()
    return render(request, 'patients/patient_list.html', {'patients': patients})


@login_required
def add_patient(request):
    if request.method == "POST":
        Patient.objects.create(
            name=request.POST['name'],
            age=request.POST['age'],
            disease=request.POST['disease']
        )
        return redirect('/patients/')   
    return render(request, 'patients/patient_form.html')  


@login_required
def edit_patient(request, id):
    patient = Patient.objects.get(id=id)
    if request.method == "POST":
        patient.name = request.POST['name']
        patient.age = request.POST['age']
        patient.disease = request.POST['disease']
        patient.save()
        return redirect('/patients/')
    return render(request, 'patients/patient_form.html', {'patient': patient})


@login_required
def delete_patient(request, id):
    patient = Patient.objects.get(id=id)
    patient.delete()
    return redirect('/patients/')
