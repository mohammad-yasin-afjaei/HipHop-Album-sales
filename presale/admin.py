"""
Admin configuration for presale app.
"""
from django.contrib import admin
from django.utils.html import format_html
from .models import PreSaleOrder


@admin.register(PreSaleOrder)
class PreSaleOrderAdmin(admin.ModelAdmin):
    list_display = [
        'id', 'full_name', 'email', 'amount_display', 
        'status_badge', 'authority', 'ref_id', 'created_at'
    ]
    list_filter = ['status', 'created_at']
    search_fields = ['full_name', 'email', 'authority', 'ref_id']
    readonly_fields = [
        'id', 'authority', 'ref_id', 'created_at', 'updated_at'
    ]
    fieldsets = (
        ('Order Information', {
            'fields': ('id', 'full_name', 'email', 'amount', 'created_at', 'updated_at')
        }),
        ('Payment Status', {
            'fields': ('status', 'authority', 'ref_id')
        }),
    )
    
    def amount_display(self, obj):
        """Display amount in formatted style"""
        return f'{obj.amount:,} تومان'
    amount_display.short_description = 'Amount'
    
    def status_badge(self, obj):
        """Display status as colored badge"""
        colors = {
            'pending': '#FFA500',
            'paid': '#28a745',
            'failed': '#dc3545',
            'canceled': '#6c757d',
        }
        color = colors.get(obj.status, '#000000')
        return format_html(
            '<span style="background-color: {}; color: white; padding: 3px 10px; border-radius: 3px; font-weight: bold;">{}</span>',
            color,
            obj.get_status_display()
        )
    status_badge.short_description = 'Status'
