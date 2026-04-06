from django.shortcuts import render

def home(request):
    # handle data and prepare for UI
    return render(request, "main/portfolio.html")


projects = {
    "1": {
        "name":"Orion Dashboard",
        "my_role": "Lead Engineer",
        # "link": ""
    },
    "2": {
        "name":"Project 2",
        "my_role": "System Engineer"
    },
    "3": {
        "name":"Project 3",
        "my_role": "Cloud Engineer"
    }
}

def project_detail(request, project_id):
    print("------------------------Someone is trying to access project detail page")
    print("------------------------Project id is ", project_id, type(project_id))
    
    project = projects[project_id]
    print(project)
    
    context = {
        "project_detail": project
    }
    
    return render(request, "main/project-detail.html", context)