from django.db import models


class Project(models.Model):
    CATEGORY_CHOICES = [
        ('web', 'Web Platform'),
        ('ai',  'AI System'),
        ('sec', 'Security'),
        ('sys', 'Systems'),
    ]
    slug        = models.SlugField(unique=True)
    title       = models.CharField(max_length=120)
    client      = models.CharField(max_length=120)
    category    = models.CharField(max_length=20, choices=CATEGORY_CHOICES)
    tagline     = models.CharField(max_length=200)
    description = models.TextField()
    stack       = models.JSONField(default=list)
    outcome     = models.CharField(max_length=300, blank=True)
    year        = models.PositiveSmallIntegerField()
    order       = models.PositiveSmallIntegerField(default=0)
    featured    = models.BooleanField(default=False)

    class Meta:
        ordering = ['order', '-year']

    def __str__(self):
        return self.title


class SkillGroup(models.Model):
    name  = models.CharField(max_length=60)
    order = models.PositiveSmallIntegerField(default=0)

    class Meta:
        ordering = ['order']

    def __str__(self):
        return self.name


class Skill(models.Model):
    group = models.ForeignKey(SkillGroup, related_name='skills', on_delete=models.CASCADE)
    name  = models.CharField(max_length=80)
    order = models.PositiveSmallIntegerField(default=0)

    class Meta:
        ordering = ['order']

    def __str__(self):
        return self.name


class ContactSubmission(models.Model):
    INTENT_CHOICES = [
        ('employer', 'Employer / Recruiter'),
        ('client',   'Potential Client'),
        ('collab',   'Collaboration'),
        ('other',    'Other'),
    ]
    name       = models.CharField(max_length=120)
    email      = models.EmailField()
    intent     = models.CharField(max_length=20, choices=INTENT_CHOICES, default='other')
    message    = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    read       = models.BooleanField(default=False)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.name} <{self.email}>"
