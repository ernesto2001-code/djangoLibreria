from django.contrib import admin
from .models import Autor, Editoria, Libros
# Register your models here.
admin.site.register(Autor)
admin.site.register(Editoria)
admin.site.register(Libros)