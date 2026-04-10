from django.contrib import admin
from main.models import Project, Skill, Experience, Query, Tech, ProjectTech

admin.site.register(Project)
admin.site.register(Skill)
admin.site.register(Experience)
admin.site.register(Query)
admin.site.register(Tech)
admin.site.register(ProjectTech)