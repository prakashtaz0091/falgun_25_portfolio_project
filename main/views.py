from django.shortcuts import render, redirect
from main.models import Project, Skill, Experience, Query
from django.db import IntegrityError
from main.forms import ContactForm


def contact_form_handle(request):
    submitted_form = ContactForm(request.POST, request=request)
    
    if submitted_form.is_valid():
        submitted_form.save()
        return redirect("home_page")
    else:
        projects_from_db = Project.objects.all()
        skills_from_db = Skill.objects.all()
        experiences_from_db = Experience.objects.all()
        context = {
            "projects": projects_from_db,
            "message": "Welcome to my portfolio site...",
            "skills": skills_from_db,
            "experiences": experiences_from_db,
            "contact_form": submitted_form
        }
        return render(request, "main/portfolio.html", context)


def user_message_handle(request):
    print("-------------User tried to send a message")
    # print(request.POST)
    # full_name = request.POST["full_name"]
    form_full_name = request.POST.get("full_name")
    form_email = request.POST.get("email")
    form_subject = request.POST.get("subject")
    form_message = request.POST.get("message")
    
    # try:
    #     Query.objects.create(
    #         full_name=form_full_name,
    #         email=form_email,
    #         subject=form_subject,
    #         message=form_message  
    #     )
    # except IntegrityError as e:
    #     print(e)
    # else:
    #     print("----------Query saved to db successfully")
    # if len(form_full_name.strip()) < 3:
    #     print("Invalid full name")
        # return 
        
    q, created = Query.objects.get_or_create(
        email=form_email,
        defaults={
            "full_name": form_full_name,
            "subject":form_subject,
            "message": form_message
        }
    )
    
    if created:
        print("Your message has been saved successfully")
    else:
        print("Message from this email already exists")
    
    return redirect("home_page")


def home(request):
    # handle data and prepare for UI
    
    projects_from_db = Project.objects.all()
    skills_from_db = Skill.objects.all()
    experiences_from_db = Experience.objects.all()
    
    contact_form = ContactForm()
    
    context = {
        "projects": projects_from_db,
        "message": "Welcome to my portfolio site...",
        "skills": skills_from_db,
        "experiences": experiences_from_db,
        "contact_form": contact_form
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