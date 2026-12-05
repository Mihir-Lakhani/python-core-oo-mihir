"""5.4 - Payment Provider Loader from Configuration - Intermediate

Industry scenario:
    Checkout chooses Razorpay in India and Stripe elsewhere from config,
    without importing every provider at startup.

Task:
    Under payments/providers/ keep one module per provider with charge(amount).
    Write get_provider(name) using importlib.import_module.
    Unknown names raise ProviderNotFoundError listing available providers.

Sample input:
    config = {'provider': 'razorpay'}
    get_provider(config['provider']).charge(500)
    get_provider('paypal')

Sample output:
    Charged 500 via razorpay
    ProviderNotFoundError: 'paypal' not found. Available: razorpay, stripe

Industry skill learned:
    Dynamic imports and configuration-driven design.

Solution note:
    These are local provider simulations. They do not send payments.
"""

from importlib import import_module
from types import ModuleType

AVAILABLE_PROVIDERS = ("razorpay", "stripe")


class ProviderNotFoundError(LookupError):
    """Raised when configuration names an unavailable payment provider."""


def get_provider(name: str) -> ModuleType:
    """Import only the requested, explicitly supported provider module."""
    if name not in AVAILABLE_PROVIDERS:
        available = ", ".join(AVAILABLE_PROVIDERS)
        raise ProviderNotFoundError(f"'{name}' not found. Available: {available}")
    return import_module(f".providers.{name}", package=__package__)


def main() -> None:
    """Read provider configuration and demonstrate a simulated charge."""
    try:
        config = {"provider": input("Provider [razorpay]: ").strip() or "razorpay"}
        provider = get_provider(config["provider"])
        amount = float(input("Amount: "))
        provider.charge(amount)
    except ProviderNotFoundError as error:
        print("ProviderNotFoundError:", error)
    except ValueError as error:
        print("Invalid input:", error)


if __name__ == "__main__":
    main()
