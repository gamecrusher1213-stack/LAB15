from django.db import models

class Category(models.Model):
    name = models.CharField(max_length=100)
    
    def __str__(self):
        return self.name

class Company(models.Model):
    Director = models.CharField(max_length=100)
    Ice = models.CharField(max_length=100)
    
class Product(models.Model):
    category = models.ForeignKey(Category, on_delete=models.CASCADE)
    Company = models.ForeignKey(Company, on_delete=models.CASCADE, blank=True, null=True)
    title = models.CharField(max_length=200)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    description = models.TextField()

    def __str__(self):
        return self.title

class Review(models.Model):
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    author = models.CharField(max_length=100)
    rating = models.IntegerField()


    
    def __str__(self):
        return f"Review for {self.product.title}"