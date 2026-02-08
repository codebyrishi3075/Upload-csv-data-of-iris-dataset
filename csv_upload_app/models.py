from django.db import models


class UploadedCSV(models.Model):
    # file = models.FileField(upload_to='csv_files/')
    sepal_length = models.FloatField()
    sepal_width = models.FloatField()
    petal_length = models.FloatField()
    petal_width = models.FloatField()
    species = models.CharField(max_length=100)
    uploaded_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.sepal_length},{self.sepal_width},{self.petal_length},{self.petal_width},{self.species}"