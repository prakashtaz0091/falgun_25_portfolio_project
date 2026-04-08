from django.shortcuts import render
from main.models import Project, Skill, Experience

def home(request):
    # handle data and prepare for UI
    
    projects_from_db = Project.objects.all()
    skills_from_db = Skill.objects.all()
    experiences_from_db = Experience.objects.all()
    
    context = {
        "projects": projects_from_db,
        "message": "Welcome to my portfolio site...",
        "skills": skills_from_db,
        "experiences": experiences_from_db
    }
    return render(request, "main/portfolio.html", context)



def project_detail(request, project_id):
    print("------------------------Someone is trying to access project detail page")
    print("------------------------Project id is ", project_id, type(project_id))
    
    project = Project.objects.get(id=project_id)
    # print(project)
    
    context = {
        "project_detail": project
    }
    
    return render(request, "main/project-detail.html", context)