from django.contrib import admin
from .models import Skill, Experience, Project


@admin.register(Skill)
class SkillAdmin(admin.ModelAdmin):

    list_display = (
        "name",
        "proficiency",
    )


@admin.register(Experience)
class ExperienceAdmin(admin.ModelAdmin):

    list_display = (
        "company",
        "position",
        "start_date",
        "end_date",
    )

    search_fields = (
        "company",
        "position",
    )


@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):

    list_display = (
        "title",
        "technologies",
        "created_at",
    )

    search_fields = (
        "title",
        "technologies",
    )