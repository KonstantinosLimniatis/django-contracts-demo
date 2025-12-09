from django.contrib import admin
from .models import Partner, Project, Contract, Deliverable

admin.site.register(Partner)
admin.site.register(Project)
admin.site.register(Contract)
admin.site.register(Deliverable)
