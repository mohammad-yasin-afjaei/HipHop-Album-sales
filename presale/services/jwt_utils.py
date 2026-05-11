"""
JWT Utilities (Optional - for future authentication)
Can be used to implement token-based authentication
"""
import jwt
from datetime import datetime, timedelta
from django.conf import settings


class JWTManager:
    """
    JWT Token Manager
    Usage: Optional for stateless authentication
    """
    
    @staticmethod
    def generate_token(data, hours=None):
        """
        Generate JWT token
        
        Args:
            data: Dictionary with payload
            hours: Token expiration in hours (default from settings)
        
        Returns:
            JWT token string
        """
        if hours is None:
            hours = settings.JWT_EXPIRATION_HOURS
        
        payload = {
            **data,
            'exp': datetime.utcnow() + timedelta(hours=hours),
            'iat': datetime.utcnow(),
        }
        
        token = jwt.encode(
            payload,
            settings.JWT_SECRET_KEY,
            algorithm=settings.JWT_ALGORITHM
        )
        
        return token
    
    @staticmethod
    def verify_token(token):
        """
        Verify and decode JWT token
        
        Args:
            token: JWT token string
        
        Returns:
            dict: Decoded payload or None if invalid
        """
        try:
            payload = jwt.decode(
                token,
                settings.JWT_SECRET_KEY,
                algorithms=[settings.JWT_ALGORITHM]
            )
            return payload
        except jwt.ExpiredSignatureError:
            return None
        except jwt.InvalidTokenError:
            return None
