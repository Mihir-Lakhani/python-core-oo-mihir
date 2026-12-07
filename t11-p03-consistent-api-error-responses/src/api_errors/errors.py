"""11.3 · Consistent API Error Responses · Hard
Industry scenario: A public API leaked database error text to clients and returned different
error shapes from different endpoints. The platform team wants one error contract.
Task: Create AppError with subclasses UserNotFound (404) and ServiceUnavailable (503). Write
to_response(exc) -> (status, body). Wrap a low-level TimeoutError using raise ServiceUnavailable(...) from
exc and log the original cause, but never expose it in the body. Unknown exceptions return a
generic 500.
Sample Input:
to_response(UserNotFound(42))
 to_response(ServiceUnavailable('orders'))        # raised from TimeoutError
 to_response(ValueError('db password is x'))
Sample Output:
(404, {'error': {'code': 'USER_NOT_FOUND', 'message': 'User 42 not found'}})
 (503, {'error': {'code': 'SERVICE_UNAVAILABLE', 'message': 'orders is unavailable'}})
 (500, {'error': {'code': 'INTERNAL', 'message': 'Internal server error'}})
Industry skill learned: Exception hierarchies, chaining with raise from, and not leaking
internals.

Solution notes:
simulate_timeout demonstrates a local TimeoutError and logs its traceback
before chaining it to a public ServiceUnavailable error. API response bodies
contain only the intended public message or the generic internal-error message.
"""

import logging

logger = logging.getLogger(__name__)


class AppError(Exception):
    status = 500
    code = "INTERNAL"


class UserNotFound(AppError):
    status = 404
    code = "USER_NOT_FOUND"

    def __init__(self, user_id):
        super().__init__(f"User {user_id} not found")


class ServiceUnavailable(AppError):
    status = 503
    code = "SERVICE_UNAVAILABLE"

    def __init__(self, service):
        super().__init__(f"{service} is unavailable")


def to_response(exc):
    if isinstance(exc, AppError):
        return exc.status, {"error": {"code": exc.code, "message": str(exc)}}
    return 500, {"error": {"code": "INTERNAL", "message": "Internal server error"}}


def simulate_timeout(service):
    try:
        raise TimeoutError("Database connection timed out")
    except TimeoutError as exc:
        logger.exception("Service %s failed", service)
        raise ServiceUnavailable(service) from exc


if __name__ == "__main__":
    logging.basicConfig(level=logging.ERROR, format="%(levelname)s: %(message)s")
    kind = input("Error example (user/service/unknown): ").strip().lower()
    if kind not in ("user", "service", "unknown"):
        print("Choose user, service, or unknown")
    else:
        try:
            if kind == "user":
                raise UserNotFound(input("User ID: "))
            if kind == "service":
                simulate_timeout(input("Service name: ").strip() or "orders")
            else:
                raise ValueError(input("Internal error text: "))
        except Exception as error:
            print(to_response(error))
