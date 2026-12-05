"""8.5 · Insurance Premium Engine with Template Method · Hard
Industry scenario: An insurer sells health and motor policies. Both follow the same premium
workflow (base premium, risk loading, discounts, final amount), but each step differs by product.
Task: Create abstract Policy with a concrete premium() that calls base_premium(), risk_loading() and
discounts(). Implement HealthPolicy (base 1 percent of sum insured, age 40 and above loads 20
percent of base, smoker loads 30 percent of base) and MotorPolicy (base 3 percent of IDV, minus
no-claim bonus percentage).
Sample Input:
HealthPolicy(age=45, sum_insured=500000, smoker=True).premium()
 MotorPolicy(idv=600000, ncb_pct=20).premium()
Sample Output:
"""

from abc import ABC, abstractmethod
from math import isfinite


class Policy(ABC):
    """Fix the workflow while allowing products to implement individual steps."""

    def premium(self) -> float:
        """Calculate base plus risk loading minus discounts."""
        return round(self.base_premium() + self.risk_loading() - self.discounts(), 2)

    @abstractmethod
    def base_premium(self) -> float:
        raise NotImplementedError

    @abstractmethod
    def risk_loading(self) -> float:
        raise NotImplementedError

    @abstractmethod
    def discounts(self) -> float:
        raise NotImplementedError


class HealthPolicy(Policy):
    """Health cover with additive age and smoking loadings on the base."""

    def __init__(self, age: int, sum_insured: float, smoker: bool = False) -> None:
        if type(age) is not int or age < 0:
            raise ValueError("Age must be a non-negative integer")
        if not isfinite(sum_insured) or sum_insured < 0:
            raise ValueError("Sum insured must be finite and non-negative")
        self.age = age
        self.sum_insured = sum_insured
        self.smoker = smoker

    def base_premium(self) -> float:
        return self.sum_insured * 0.01

    def risk_loading(self) -> float:
        base = self.base_premium()
        loading = base * 0.20 if self.age >= 40 else 0.0
        if self.smoker:
            loading += base * 0.30
        return loading

    def discounts(self) -> float:
        return 0.0


class MotorPolicy(Policy):
    """Motor cover discounts its base premium by the no-claim bonus."""

    def __init__(self, idv: float, ncb_pct: float = 0) -> None:
        if not isfinite(idv) or idv < 0:
            raise ValueError("IDV must be finite and non-negative")
        if not isfinite(ncb_pct) or not 0 <= ncb_pct <= 100:
            raise ValueError("No-claim bonus must be between 0 and 100")
        self.idv = idv
        self.ncb_pct = ncb_pct

    def base_premium(self) -> float:
        return self.idv * 0.03

    def risk_loading(self) -> float:
        return 0.0

    def discounts(self) -> float:
        return self.base_premium() * self.ncb_pct / 100


def main() -> None:
    """Read policy-specific inputs and run the shared premium workflow."""
    try:
        kind = input("Policy (health/motor): ").strip().lower()
        policy: Policy
        if kind == "health":
            age = int(input("Age: "))
            insured = float(input("Sum insured: "))
            answer = input("Smoker (yes/no): ").strip().lower()
            if answer not in ("yes", "no"):
                raise ValueError("Enter yes or no for smoker")
            policy = HealthPolicy(age, insured, answer == "yes")
        elif kind == "motor":
            policy = MotorPolicy(
                float(input("IDV: ")), float(input("No-claim bonus percentage: "))
            )
        else:
            raise ValueError("Choose health or motor")
        print(policy.premium())
    except ValueError as error:
        print("Invalid input:", error)


if __name__ == "__main__":
    main()
