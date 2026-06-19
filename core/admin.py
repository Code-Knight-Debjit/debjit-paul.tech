from django.contrib import admin
from .models import Project, SkillGroup, Skill, ContactSubmission


@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display  = ['title', 'client', 'category', 'year', 'featured', 'order']
    list_editable = ['featured', 'order']
    prepopulated_fields = {'slug': ('title',)}


@admin.register(SkillGroup)
class SkillGroupAdmin(admin.ModelAdmin):
    list_display  = ['name', 'order']
    list_editable = ['order']


@admin.register(Skill)
class SkillAdmin(admin.ModelAdmin):
    list_display  = ['name', 'group', 'order']
    list_editable = ['order']
    list_filter   = ['group']


@admin.register(ContactSubmission)
class ContactSubmissionAdmin(admin.ModelAdmin):
    list_display  = ['name', 'email', 'intent', 'created_at', 'read']
    list_filter   = ['intent', 'read']
    readonly_fields = ['name', 'email', 'intent', 'message', 'created_at']
