
from django.shortcuts import render, redirect
from django.contrib import messages
from django.core.exceptions import ValidationError
from django.core.validators import validate_email
from .models import AdmissionEnquiry,ContactEnquiry
from django.urls import reverse


# HOME PAGE
def home(request):

    if request.method == "POST":

        if request.POST.get("form_type") != "admission":
            messages.error(request, "Invalid form submission.")
            return redirect("home")

        parent_name = request.POST.get("parent_name", "").strip()
        student_name = request.POST.get("student_name", "").strip()
        email = request.POST.get("email", "").strip()
        phone = request.POST.get("phone", "").strip()
        admission_class = request.POST.get("admission_class", "").strip()
        message = request.POST.get("message", "").strip()

        if not all([
            parent_name,
            student_name,
            email,
            phone,
            admission_class
        ]):
            messages.error(request, "Please fill all required fields.")
            return redirect("home")

        try:
            validate_email(email)
        except ValidationError:
            messages.error(request, "Please enter a valid email address.")
            return redirect("home")

        AdmissionEnquiry.objects.create(
            parent_name=parent_name,
            student_name=student_name,
            email=email,
            phone=phone,
            admission_class=admission_class,
            message=message
        )

        messages.success(
            request,
            "Your admission enquiry has been submitted successfully!"
        )

        return redirect("home")

    return render(request, 'index.html')


# ABOUT PAGE
def about(request):
    return render(request, 'about.html')


# CONTACT PAGE
def contact(request):

    if request.method == "POST":

        name = request.POST.get("name", "").strip()
        email = request.POST.get("email", "").strip()
        phone = request.POST.get("phone", "").strip()
        subject = request.POST.get("subject", "").strip()
        message = request.POST.get("message", "").strip()

        if not all([name, email, phone, subject, message]):
            messages.error(request, "Please fill all required fields.")
            return redirect(reverse("contact") + "#contact-enquiry")

        try:
            validate_email(email)
        except ValidationError:
            messages.error(request, "Please enter a valid email address.")
            return redirect(reverse("contact") + "#contact-enquiry")

        ContactEnquiry.objects.create(
            name=name,
            email=email,
            phone=phone,
            subject=subject,
            message=message
        )

        messages.success(
            request,
            "Your message has been submitted successfully!"
        )

        return redirect(reverse("contact") + "#contact-enquiry")

    return render(request, 'contact.html')

def facilities(request):
    return render(request, 'facilities.html')


# GALLERY PAGE
def gallery(request):
    return render(request, 'gallery.html')


# CURRICULUM PAGE
def curriculum(request):
    return render(request, 'curriculum.html')


# CLASSES PAGE
def classes(request):
    return render(request, 'classes.html')
