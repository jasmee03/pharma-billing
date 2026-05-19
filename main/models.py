from django.db import models

class Medicine(models.Model):
    code = models.CharField(max_length=50, default="")
    name = models.CharField(max_length=100)
    quantity = models.IntegerField(default=0)
    price = models.IntegerField()
    purpose = models.CharField(max_length=200, default="")

    def __str__(self):
        return self.name


# ⚠️ THIS MUST EXIST (your error says missing this)
class Sale(models.Model):
    medicine = models.ForeignKey(Medicine, on_delete=models.CASCADE)
    qty = models.IntegerField()
    total = models.IntegerField()
    date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.medicine.name} - {self.qty}"