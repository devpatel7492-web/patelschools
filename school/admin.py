from django.contrib import admin
from .models import AdmissionEnquiry,ContactEnquiry

admin.site.site_header = "Patel International School"
admin.site.site_title = "PIS Admin Portal"
admin.site.index_title = "School Administration Dashboard"

@admin.register(AdmissionEnquiry)
class AdmissionEnquiryAdmin(admin.ModelAdmin):
    list_display=(
        "student_name",
        "parent_name",
        'email',
        "phone",
        "admission_class",
        "submitted_at",
    )
    search_fields=(
        "student_name",
        "parent_name",
        "email",
    )
    list_filter=("admission_class","submitted_at")

@admin.register(ContactEnquiry)
class ContactEnquiryAdmin(admin.ModelAdmin):
    list_display=(
        "name",
        "email",
        "phone",
        "subject",
        "submitted_at",
    )
    search_fields=("name","email","subject")
    list_filter=("subject","submitted_at")
    