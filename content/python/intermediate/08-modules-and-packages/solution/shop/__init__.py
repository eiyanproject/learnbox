# The package's public names: callers write `from shop import Cart`
# without knowing which file it lives in.
from .cart import Cart
from .pricing import TAX_RATE, apply_discount

__all__ = ["Cart", "apply_discount", "TAX_RATE"]
