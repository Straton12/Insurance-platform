# models.py - Add these to your existing models

from django.contrib.auth.models import User
from django.db import models
from django.utils import timezone

class ClaimRecord(models.Model):
    """
    Stores a single claim entry with detailed financial and medical claim information.
    """
    admit_id = models.CharField(max_length=32)
    icd10_code = models.CharField(max_length=32)
    encounter = models.CharField(max_length=64)
    service_code = models.CharField(max_length=64)
    quantity = models.IntegerField()
    amount = models.DecimalField(max_digits=12, decimal_places=2)
    service_id = models.CharField(max_length=32)
    benefit = models.CharField(max_length=128)
    benefit_desc = models.CharField(max_length=256)
    
    # Made nullable to allow missing dates
    claim_prov_date = models.DateField(null=True, blank=True)
    claim_pod = models.CharField(max_length=16)
    dob = models.DateField(null=True, blank=True)
    
    gender = models.CharField(max_length=8)
    dependent_type = models.CharField(max_length=32)
    ailment = models.CharField(max_length=128)
    claim_me = models.CharField(max_length=64)
    claim_ce = models.CharField(max_length=64)
    claim_in_global = models.CharField(max_length=64)
    claim_pa = models.CharField(max_length=64)
    claim_pr = models.CharField(max_length=64)
    prov_name = models.CharField(max_length=128)
    pol_id = models.CharField(max_length=32)
    pol_name = models.CharField(max_length=128)
    cost_center = models.CharField(max_length=128)
    
    # Fraud tracking fields
    fraud_status = models.CharField(
        max_length=20, 
        choices=[
            ('pending', 'Pending Review'),
            ('under_review', 'Under Review'),
            ('approved', 'Approved - Not Fraud'),
            ('rejected', 'Rejected - Fraud'),
        ],
        default='pending'
    )
    fraud_flag = models.BooleanField(default=False)
    reviewed_by = models.ForeignKey(
        User, 
        on_delete=models.SET_NULL, 
        null=True, 
        blank=True,
        related_name='reviewed_claims'
    )
    reviewed_at = models.DateTimeField(null=True, blank=True)
    review_notes = models.TextField(blank=True)
    fraud_score = models.DecimalField(max_digits=5, decimal_places=2, default=0.00)

    def __str__(self):
        return f"Claim {self.admit_id} - {self.service_code} - {self.amount}"

    class Meta:
        verbose_name = "Claim Record"
        verbose_name_plural = "Claim Records"
        ordering = ['-claim_prov_date']



class FraudReviewAudit(models.Model):
    """
    Audit trail for fraud reviews
    """
    claim = models.ForeignKey(ClaimRecord, on_delete=models.CASCADE, related_name='audit_trail')
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    action = models.CharField(max_length=50)  # 'review_started', 'marked_fraud', 'marked_clean'
    previous_status = models.CharField(max_length=20)
    new_status = models.CharField(max_length=20)
    notes = models.TextField(blank=True)
    timestamp = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-timestamp']


# Your existing UserProfile and GeneratedReport models remain the same
class UserProfile(models.Model):
    """
    Extends the built-in User model with roles for role-based access control.
    """
    ROLE_CHOICES = [
        ('admin', 'Admin'),
        ('safaricom', 'Safaricom'),
        ('manager', 'Manager'),
        ('viewer', 'Viewer'),
    ]
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    role = models.CharField(max_length=20, choices=ROLE_CHOICES, default='viewer')

    def __str__(self):
        return f"{self.user.username} ({self.get_role_display()})"

    class Meta:
        verbose_name = "User Profile"
        verbose_name_plural = "User Profiles"
        

class GeneratedReport(models.Model):
    title = models.CharField(max_length=255)
    description = models.TextField(blank=True)
    pdf_file = models.FileField(upload_to='reports/')
    generated_by = models.ForeignKey(User, on_delete=models.CASCADE)
    generated_at = models.DateTimeField(auto_now_add=True)
    page_source = models.CharField(max_length=100, default='home')

    def __str__(self):
        return f"{self.title} - {self.generated_at.strftime('%Y-%m-%d')}"

    class Meta:
        verbose_name = "Generated Report"
        verbose_name_plural = "Generated Reports"
        ordering = ['-generated_at']