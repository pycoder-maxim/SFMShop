class SFMShopException(Exception):
    pass

class InsufficientStockError(SFMShopException):
    pass

class InvalidOrderError(SFMShopException):
    pass

class NegativePriceError(Exception):
    pass

class InvalidEmailError(SFMShopException):
    pass

class InvalidQuantityError(SFMShopException):
    pass

class ProductNotFoundError(SFMShopException):
    pass
