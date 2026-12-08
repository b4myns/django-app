from django.db import models

from django.utils import timezone
class Product(models.Model):
    id_prd = models.AutoField(primary_key=True)
    prd_name = models.CharField(max_length=150)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    created_at = models.DateTimeField(auto_now_add=True)

    category = models.ForeignKey('Category', on_delete=models.CASCADE, related_name='products')
    ingredients = models.ManyToManyField('Ingredient', related_name='products')


class Ingredient(models.Model):
    id_ing = models.AutoField(primary_key=True)
    ing_name = models.CharField(max_length=100)


class Category(models.Model):
    id_cat = models.AutoField(primary_key=True)
    cat_name = models.CharField(max_length=100)
    from django.utils import timezone
class Commande(models.Model):
    Description_cmd = models.CharField(max_length=50)
    Date_cmd = models.DateField(default=timezone.now) # Defaults to the current date
    Produit_cmd = models.ForeignKey(Product, on_delete=models.CASCADE)

def __str__(self):
 return self.Description_cmd