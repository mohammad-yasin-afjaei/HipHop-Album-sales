"""
Serializers for presale app.
"""
from rest_framework import serializers
from .models import PreSaleOrder

class PreSaleOrderSerializer(serializers.ModelSerializer):
    class Meta:
        model = PreSaleOrder
        fields = ['id', 'full_name', 'email', 'amount', 'status', 'authority', 'ref_id', 'created_at']
        read_only_fields = ['id', 'status', 'authority', 'ref_id', 'created_at']
    
    def validate_amount(self, value):
        """Validate minimum amount: 500,000 Toman"""
        if value < 500000:
            raise serializers.ValidationError(
                'حداقل مبلغ حمایت ۵۰۰٬۰۰۰ تومان است.'
            )
        return value
    
    def validate_full_name(self, value):
        """Validate full_name is not empty"""
        if not value or not value.strip():
            raise serializers.ValidationError('نام اجباری است.')
        return value.strip()
    
    def validate_email(self, value):
        """Validate email is not empty"""
        if not value or not value.strip():
            raise serializers.ValidationError('ایمیل اجباری است.')
        return value.strip()
