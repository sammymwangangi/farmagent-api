class DomainException(Exception):
    """Base exception for domain errors"""
    pass


class BookingNotFoundError(DomainException):
    pass


class PaymentFailedError(DomainException):
    pass


class UnauthorizedError(DomainException):
    pass


class ValidationError(DomainException):
    pass


class InsufficientPermissionsError(DomainException):
    pass
