from django.contrib import admin
from .models import members

class MemberAdmin(admin.ModelAdmin):
    list_display = ("firstname","lastname")

# register your model here
admin.site.register(members,MemberAdmin)
