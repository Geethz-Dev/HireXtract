from django.urls import path
from .views import job_list, apply_job, home, job_detail

urlpatterns = [
    path("", home, name="home"),
    path("jobs/", job_list, name="job_list"),
    path("jobs/<int:job_id>/", job_detail, name="job_detail"),   # NEW
    path("<int:job_id>/apply/", apply_job, name="apply_job"),
]
