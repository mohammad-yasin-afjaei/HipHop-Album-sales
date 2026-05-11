"""
Zarinpal payment service integration.
Handles request and verification of payments through Zarinpal gateway.
"""
import logging
import requests
from django.conf import settings

logger = logging.getLogger(__name__)

# Zarinpal API endpoints
ZARINPAL_REQUEST_URL = 'https://api.zarinpal.com/pg/v4/payment/request.json'
ZARINPAL_VERIFY_URL = 'https://api.zarinpal.com/pg/v4/payment/verify.json'
ZARINPAL_START_PAY_URL = 'https://www.zarinpal.com/pg/StartPay'

# Sandbox endpoints
ZARINPAL_REQUEST_URL_SANDBOX = 'https://sandbox.zarinpal.com/pg/v4/payment/request.json'
ZARINPAL_VERIFY_URL_SANDBOX = 'https://sandbox.zarinpal.com/pg/v4/payment/verify.json'
ZARINPAL_START_PAY_URL_SANDBOX = 'https://sandbox.zarinpal.com/pg/StartPay'

REQUEST_TIMEOUT = 10  # seconds


class ZarinpalError(Exception):
    """Custom exception for Zarinpal service errors"""
    pass


class ZarinpalService:
    """
    Zarinpal payment gateway service
    
    Documentation: https://doc.zarinpal.com/
    """
    
    def __init__(self):
        self.merchant_id = settings.ZARINPAL_MERCHANT_ID
        self.is_sandbox = settings.ZARINPAL_SANDBOX
        self.site_url = settings.SITE_URL
        
        if self.is_sandbox:
            self.request_url = ZARINPAL_REQUEST_URL_SANDBOX
            self.verify_url = ZARINPAL_VERIFY_URL_SANDBOX
            self.start_pay_url = ZARINPAL_START_PAY_URL_SANDBOX
        else:
            self.request_url = ZARINPAL_REQUEST_URL
            self.verify_url = ZARINPAL_VERIFY_URL
            self.start_pay_url = ZARINPAL_START_PAY_URL
    
    def request_payment(self, order):
        """
        Request payment from Zarinpal.
        
        Args:
            order: PreSaleOrder instance
        
        Returns:
            dict: {
                'success': bool,
                'authority': str (if success),
                'payment_url': str (if success),
                'error': str (if failed)
            }
        """
        if not self.merchant_id:
            logger.error('ZARINPAL_MERCHANT_ID is not configured')
            return {
                'success': False,
                'error': 'سیستم پرداخت تنظیم نشده است. لطفا با مدیریت تماس بگیرید.'
            }
        
        # Prepare request payload
        callback_url = f'{self.site_url}/payment/callback/'
        
        payload = {
            'merchant_id': self.merchant_id,
            'amount': order.amount,
            'description': f'پیش‌فروش آلبوم - سفارش #{order.id}',
            'email': order.email,
            'mobile': None,  # Optional
            'callback_url': callback_url,
        }
        
        try:
            response = requests.post(
                self.request_url,
                json=payload,
                timeout=REQUEST_TIMEOUT
            )
            response.raise_for_status()
            
            result = response.json()
            
            # Check response status
            if result.get('data', {}).get('code') == 100:
                authority = result['data']['authority']
                payment_url = f'{self.start_pay_url}/{authority}'
                
                logger.info(f'Payment requested for order {order.id}, authority: {authority}')
                
                return {
                    'success': True,
                    'authority': authority,
                    'payment_url': payment_url,
                }
            else:
                error_message = result.get('errors', {}).get('message', 'خطای نامشخص')
                logger.warning(f'Zarinpal request failed for order {order.id}: {error_message}')
                return {
                    'success': False,
                    'error': f'خطا در درخواست پرداخت: {error_message}'
                }
        
        except requests.exceptions.Timeout:
            logger.error(f'Zarinpal request timeout for order {order.id}')
            return {
                'success': False,
                'error': 'زمان‌مان برای اتصال به سیستم پرداخت تمام شد. لطفا دوباره تلاش کنید.'
            }
        except requests.exceptions.RequestException as e:
            logger.error(f'Zarinpal request error for order {order.id}: {str(e)}')
            return {
                'success': False,
                'error': 'خطا در اتصال به سیستم پرداخت. لطفا بعداً دوباره تلاش کنید.'
            }
        except Exception as e:
            logger.error(f'Unexpected error in request_payment: {str(e)}')
            return {
                'success': False,
                'error': 'خطای نامشخص رخ داده است.'
            }
    
    def verify_payment(self, order, authority):
        """
        Verify payment with Zarinpal.
        
        Args:
            order: PreSaleOrder instance
            authority: Authority code from callback
        
        Returns:
            dict: {
                'success': bool,
                'ref_id': str (if verified),
                'error': str (if failed)
            }
        """
        if not self.merchant_id:
            logger.error('ZARINPAL_MERCHANT_ID is not configured for verification')
            return {
                'success': False,
                'error': 'سیستم پرداخت تنظیم نشده است.'
            }
        
        payload = {
            'merchant_id': self.merchant_id,
            'authority': authority,
            'amount': order.amount,
        }
        
        try:
            response = requests.post(
                self.verify_url,
                json=payload,
                timeout=REQUEST_TIMEOUT
            )
            response.raise_for_status()
            
            result = response.json()
            
            # Check verification status
            if result.get('data', {}).get('code') == 100:
                ref_id = result['data']['ref_id']
                logger.info(f'Payment verified for order {order.id}, ref_id: {ref_id}')
                
                return {
                    'success': True,
                    'ref_id': ref_id,
                }
            else:
                error_code = result.get('errors', {}).get('code', 'نامشخص')
                logger.warning(f'Payment verification failed for order {order.id}: code {error_code}')
                return {
                    'success': False,
                    'error': 'پرداخت تایید نشد. لطفا مجدد تلاش کنید یا با پشتیبانی تماس بگیرید.'
                }
        
        except requests.exceptions.Timeout:
            logger.error(f'Zarinpal verification timeout for order {order.id}')
            return {
                'success': False,
                'error': 'زمان‌مان برای تائید پرداخت تمام شد.'
            }
        except requests.exceptions.RequestException as e:
            logger.error(f'Zarinpal verification error for order {order.id}: {str(e)}')
            return {
                'success': False,
                'error': 'خطا در تائید پرداخت.'
            }
        except Exception as e:
            logger.error(f'Unexpected error in verify_payment: {str(e)}')
            return {
                'success': False,
                'error': 'خطای نامشخص رخ داده است.'
            }
