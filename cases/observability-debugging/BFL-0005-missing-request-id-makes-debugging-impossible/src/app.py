import json
import logging
from uuid import uuid4

from fastapi import FastAPI, Request, status
from fastapi.responses import JSONResponse

from repository import create_payment_attempt
from schemas import PaymentResponse


logger = logging.getLogger("bfl_0005.fixed")


def create_app() -> FastAPI:
    app = FastAPI(title="BFL-0005")

    @app.middleware("http")
    async def request_id_middleware(request: Request, call_next):
        request_id = request.headers.get("X-Request-ID") or str(uuid4())
        request.state.request_id = request_id
        response = await call_next(request)
        response.headers["X-Request-ID"] = request_id
        return response

    @app.post(
        "/orders/{order_id}/pay",
        response_model=PaymentResponse,
        status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
    )
    async def pay_order(request: Request, order_id: int) -> JSONResponse:
        attempt = create_payment_attempt(user_id=42, order_id=order_id)
        request_id = request.state.request_id

        logger.error(json.dumps({
            "event": "order_not_found",
            "request_id": request_id,
            "user_id": attempt.user_id,
            "order_id": order_id,
        }))
        logger.error(json.dumps({
            "event": "payment_failed",
            "request_id": request_id,
            "user_id": attempt.user_id,
            "order_id": order_id,
        }))
        logger.error(json.dumps({
            "event": "database_error",
            "request_id": request_id,
            "user_id": attempt.user_id,
            "order_id": order_id,
        }))

        return JSONResponse(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            content={"status": "failed", "user_id": attempt.user_id},
        )

    return app
