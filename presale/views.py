"""
Views for presale app.
"""
import json
import logging
from django.shortcuts import render, redirect
from django.http import JsonResponse
from django.views.decorators.http import require_http_methods
from django.views.decorators.csrf import csrf_exempt
from django.middleware.csrf import get_token
from rest_framework import serializers as drf_serializers

from .models import PreSaleOrder
from .serializers import PreSaleOrderSerializer
from .services.zarinpal import ZarinpalService

logger = logging.getLogger(__name__)


def index(request):
    """Main landing page for pre-sale"""
    csrf_token = get_token(request)
    context = {
        'csrf_token': csrf_token,
    }
    return render(request, 'presale/index.html', context)


@require_http_methods(['POST'])
def create_order(request):
    """
    API endpoint to create pre-sale order.
    
    POST /api/orders/create/
    
    Request body:
    {
        "full_name": "...",
        "email": "...",
        "amount": 500000
    }
    
    Response:
    {
        "ok": true,
        "order_id": 1,
        "payment_url": "...",
        "status": "pending"
    }
    or
    {
        "ok": false,
        "error": "..."
    }
    """
    try:
        data = json.loads(request.body)
    except json.JSONDecodeError:
        return JsonResponse({
            'ok': False,
            'error': 'درخواست نامعتبر است.'
        }, status=400)
    
    # Validate input
    serializer = PreSaleOrderSerializer(data=data)
    if not serializer.is_valid():
        # Return first error found
        first_error = None
        for field, errors in serializer.errors.items():
            if errors:
                first_error = str(errors[0])
                break
        
        return JsonResponse({
            'ok': False,
            'error': first_error or 'خطا در اعتبارسنجی اطلاعات.'
        }, status=400)
    
    # Create order
    try:
        order = PreSaleOrder.objects.create(
            full_name=serializer.validated_data['full_name'],
            email=serializer.validated_data['email'],
            amount=serializer.validated_data['amount'],
            status='pending',
        )
        
        # Request payment from Zarinpal
        zarinpal = ZarinpalService()
        payment_response = zarinpal.request_payment(order)
        
        if payment_response['success']:
            # Update order with authority
            order.authority = payment_response['authority']
            order.save()
            
            return JsonResponse({
                'ok': True,
                'order_id': order.id,
                'payment_url': payment_response['payment_url'],
                'status': order.status,
            })
        else:
            # Payment request failed
            order.status = 'failed'
            order.save()
            
            return JsonResponse({
                'ok': False,
                'error': payment_response.get('error', 'خطا در درخواست پرداخت.')
            }, status=400)
    
    except Exception as e:
        logger.error(f'Error creating order: {str(e)}')
        return JsonResponse({
            'ok': False,
            'error': 'خطای سیستم. لطفا بعداً دوباره تلاش کنید.'
        }, status=500)


@csrf_exempt
@require_http_methods(['GET', 'POST'])
def payment_callback(request):
    """
    Payment callback from Zarinpal.
    
    Zarinpal redirects here with Status and Authority query parameters.
    
    Query parameters:
    - Status: OK or FAILED
    - Authority: Payment authority code
    """
    status = request.GET.get('Status', '')
    authority = request.GET.get('Authority', '')
    
    context = {
        'success': False,
        'message': '',
        'order_id': None,
    }
    
    # Validate parameters
    if not authority:
        context['message'] = 'درخواست نامعتبر است.'
        logger.warning('Callback received without authority')
        return render(request, 'presale/payment_result.html', context, status=400)
    
    try:
        # Find order by authority
        order = PreSaleOrder.objects.get(authority=authority)
    except PreSaleOrder.DoesNotExist:
        context['message'] = 'سفارش یافت نشد.'
        logger.warning(f'Callback received for unknown authority: {authority}')
        return render(request, 'presale/payment_result.html', context, status=404)
    
    # Check payment status
    if status != 'OK':
        order.status = 'failed'
        order.save()
        context['success'] = False
        context['message'] = 'پرداخت توسط شما لغو شد یا ناموفق بود.'
        context['order_id'] = order.id
        logger.info(f'Payment failed/canceled for order {order.id}, status: {status}')
        return render(request, 'presale/payment_result.html', context)
    
    # Verify payment with Zarinpal
    zarinpal = ZarinpalService()
    verify_response = zarinpal.verify_payment(order, authority)
    
    if verify_response['success']:
        # Update order as paid
        order.status = 'paid'
        order.ref_id = verify_response['ref_id']
        order.save()
        
        context['success'] = True
        context['message'] = f'پرداخت شما با موفقیت انجام شد. شماره تراکنش: {order.ref_id}'
        context['order_id'] = order.id
        
        logger.info(f'Payment verified for order {order.id}, ref_id: {order.ref_id}')
    else:
        # Verification failed
        order.status = 'failed'
        order.save()
        
        context['success'] = False
        context['message'] = verify_response.get('error', 'خطا در تائید پرداخت.')
        context['order_id'] = order.id
        
        logger.warning(f'Payment verification failed for order {order.id}')
    
    return render(request, 'presale/payment_result.html', context)
