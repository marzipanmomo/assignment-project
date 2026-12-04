from django.db import models
from django.conf import settings

# Create your models here.

class Category(models.Model):
    GROUP_CHOICES = [
        ('room', 'Shop by Room'),
        ('aesthetic', 'Shop by Aesthetic'),
        ('type', 'Shop by Product Type'),
    ]
    name = models.CharField(max_length=100)
    slug = models.SlugField(unique=True)
    group = models.CharField(max_length=20, choices=GROUP_CHOICES)
    position = models.PositiveSmallIntegerField(default=100, help_text="Lower numbers appear first within a group")
    class Meta:
        verbose_name_plural = "categories"
        ordering = ['group', 'position', 'name']

    def __str__(self):
        return f"{self.name} ({self.get_group_display()})"

class Product(models.Model):
    name = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    price = models.DecimalField(max_digits=8, decimal_places=2)
    option = models.CharField(max_length=50, blank=True) #filters
    image = models.ImageField(upload_to='products/', blank=True)
    is_featured = models.BooleanField(default=False) #spotlight
    categories = models.ManyToManyField(Category, related_name='products')
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['name']

    def __str__(self):
        return self.name

class Order(models.Model):
    STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('processing', 'Processing'),
        ('shipped', 'Shipped'),
        ('delivered', 'Delivered'),
        ('cancelled', 'Cancelled'),
    ]

    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL,
                         null=True, related_name='orders')
    email = models.EmailField()
    phone = models.CharField(max_length=30)
    full_name = models.CharField(max_length=150)
    address = models.TextField()
    city = models.CharField(max_length=100)
    postal_code = models.CharField(max_length=20)
    notes = models.TextField(blank=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
    total = models.DecimalField(max_digits=12, decimal_places=2)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f"Order #{self.pk} ({self.full_name})"

    @property
    def progress(self):
        """Steps for the progress bar, or None for a cancelled order."""
        if self.status == 'cancelled':
            return None
        steps = [(key, label) for key, label in self.STATUS_CHOICES if key != 'cancelled']
        position = [key for key, _ in steps].index(self.status)
        return [{'label': label, 'done': i <= position, 'current': i == position} for i, (key, label) in enumerate(steps)]

class OrderItem(models.Model):
    order = models.ForeignKey(Order, on_delete=models.CASCADE, related_name='items')
    product = models.ForeignKey(Product, on_delete=models.SET_NULL, null=True, blank=True)
    name = models.CharField(max_length=200)
    price = models.DecimalField(max_digits=8, decimal_places=2)
    quantity = models.PositiveIntegerField()

    @property
    def subtotal(self):
        return self.price * self.quantity
    
class ContactMessage(models.Model):
    TOPIC_CHOICES = [
        ('query', 'General Query'),
        ('order', 'Order issue'),
        ('complaint', 'Complaint'),
        ('other', 'Other'),
    ]

    name = models.CharField(max_length=100)
    email = models.EmailField()
    topic = models.CharField(max_length=20, choices=TOPIC_CHOICES, default='query')
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.get_topic_display()} from {self.email}"