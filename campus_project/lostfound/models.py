from django.db import models
from django.contrib.auth.models import User

class ItemCategory(models.Model):
    name = models.CharField(max_length=100, unique=True)
    description = models.TextField(blank=True, null=True)

    def __str__(self):
        return self.name

class CampusItem(models.Model):
    POST_TYPES = (
        ('LOST', 'Lost'),
        ('FOUND', 'Found'),
    )
    STATUS_CHOICES = (
        ('OPEN', 'Open'),
        ('CLAIMED', 'Claimed'),
        ('CLOSED', 'Closed'),
    )

    user = models.ForeignKey(User, on_delete=models.CASCADE)
    category = models.ForeignKey(ItemCategory, on_delete=models.CASCADE)
    post_type = models.CharField(max_length=10, choices=POST_TYPES)
    title = models.CharField(max_length=150)
    description = models.TextField()
    location_found = models.CharField(max_length=200)
    incident_date = models.DateField()
    contact_phone = models.CharField(max_length=20)
    image = models.ImageField(upload_to='items/', blank=True, null=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='OPEN')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"[{self.post_type}] {self.title}"

class ItemClaim(models.Model):
    CLAIM_STATUS = (
        ('PENDING', 'Pending'),
        ('APPROVED', 'Approved'),
        ('REJECTED', 'Rejected'),
    )

    item = models.ForeignKey(CampusItem, on_delete=models.CASCADE, related_name='claims')
    claimant = models.ForeignKey(User, on_delete=models.CASCADE)
    proof_details = models.TextField()
    claim_status = models.CharField(max_length=20, choices=CLAIM_STATUS, default='PENDING')
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('item', 'claimant')

    def __str__(self):
        return f"Claim by {self.claimant.username} for {self.item.title}"