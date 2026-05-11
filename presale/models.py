"""
Models for presale app.
"""
from django.db import models
from django.core.validators import MinValueValidator

class PreSaleOrder(models.Model):
    STATUS_CHOICES = (
        ('pending', 'Pending'),
        ('paid', 'Paid'),
        ('failed', 'Failed'),
        ('canceled', 'Canceled'),
    )
    
    full_name = models.CharField(
        max_length=255,
        verbose_name='Full Name',
        help_text='نام کامل'
    )
    email = models.EmailField(verbose_name='Email')
    amount = models.PositiveIntegerField(
        validators=[MinValueValidator(500000)],
        verbose_name='Amount (Toman)',
        help_text='حداقل مبلغ: ۵۰۰٬۰۰۰ تومان'
    )
    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='pending',
        verbose_name='Status'
    )
    authority = models.CharField(
        max_length=255,
        null=True,
        blank=True,
        verbose_name='Zarinpal Authority',
        help_text='Authority کد از زرین‌پال'
    )
    ref_id = models.CharField(
        max_length=255,
        null=True,
        blank=True,
        verbose_name='Zarinpal Reference ID',
        help_text='Reference ID تراکنش زرین‌پال'
    )
    created_at = models.DateTimeField(
        auto_now_add=True,
        verbose_name='Created At'
    )
    updated_at = models.DateTimeField(
        auto_now=True,
        verbose_name='Updated At'
    )
    
    class Meta:
        db_table = 'presale_orders'
        verbose_name = 'Pre-Sale Order'
        verbose_name_plural = 'Pre-Sale Orders'
        ordering = ['-created_at']
    
    def __str__(self):
        return f'{self.full_name} - {self.amount} Toman - {self.status}'
