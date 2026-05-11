from django.db import models


class Autor(models.Model):
    nombre = models.CharField(max_length=50)
    apellido = models.CharField(max_length=50)

    def __str__(self):
        return self.nombre

class Editoria(models.Model):
    nombreEditoria = models.CharField(max_length=50)
    ciudad = models.CharField(max_length=50)

    def __str__(self):
        return self.nombreEditoria
    
class Generos(models.Model):
    tipoGenero = models.CharField(max_length=50)
    def __str__(self):
        return self.tipoGenero

class Libros(models.Model):
    nombreLibro = models.CharField(max_length=200)
    autor = models.ForeignKey(Autor, on_delete=models.CASCADE, null=False)
    genero = models.ForeignKey(Generos, on_delete=models.CASCADE, null=True)
    editora = models.ForeignKey(Editoria, on_delete=models.CASCADE, null=False)
    precio = models.DecimalField(max_digits=5, decimal_places=2)
    fechaPublicacion = models.DateField()
    imagen = models.ImageField(upload_to='media/', null=True, blank=True)
    sinopsis = models.TextField(null=True)
    disponible = models.BooleanField(default=True)
    def __str__(self):
        return self.nombreLibro