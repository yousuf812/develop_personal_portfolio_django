from django.db import models


class Skill(models.Model):
    name = models.CharField(max_length=100)
    proficiency = models.IntegerField(
        help_text="Enter proficiency percentage (0-100)"
    )

    class Meta:
        ordering = ["name"]

    def __str__(self):
        return self.name


class Experience(models.Model):
    company = models.CharField(max_length=150)
    position = models.CharField(max_length=150)
    start_date = models.DateField()
    end_date = models.DateField(blank=True, null=True)
    description = models.TextField()

    class Meta:
        ordering = ["-start_date"]

    def __str__(self):
        return f"{self.position} - {self.company}"


class Project(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField()
    technologies = models.CharField(
        max_length=255,
        help_text="Example: Django, Bootstrap, MySQL"
    )
    image = models.ImageField(
        upload_to="projects/",
        blank=True,
        null=True
    )
    project_url = models.URLField(
        blank=True,
        null=True
    )
    github_url = models.URLField(
        blank=True,
        null=True
    )
    created_at = models.DateTimeField(
        auto_now_add=True
    )

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return self.title