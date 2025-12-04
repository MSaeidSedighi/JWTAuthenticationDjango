from django.contrib import admin
from .models import Evaluation

@admin.register(Evaluation)
class EvaluationAdmin(admin.ModelAdmin):
    list_display = ['id', 'title', 'created_at', 'score']
    list_editable = ['score']
    search_fields = ['title__istartswith']

