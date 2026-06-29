from django.contrib import admin
from core.models import User,Job,Application,Candidate,Employer
# Register your models here.

admin.site.register(Job)
admin.site.register(Application)
admin.site.register(Candidate)
admin.site.register(Employer)