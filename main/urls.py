from django.urls import path
# from main.views import home, project_detail
from main import views

urlpatterns = [
    path("", views.home, name="home_page"),
    # path("project-detail/", views.project_detail, name="project_detail_page")
    path("project-detail/<project_id>/", views.project_detail, name="project_detail_page")
]