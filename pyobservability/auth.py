"""Custom authentication with session limiting support."""

import inspect
import logging
import secrets
import time
import warnings
from typing import Dict, List, Optional

from fastapi import Depends, FastAPI, HTTPException, Request, Response, WebSocket, status
from fastapi.routing import APIRoute, APIWebSocketRoute
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer

from pyobservability.config import settings
from pyobservability.session_manager import get_session_manager
from uiauth import endpoints, enums, logger, models, utils, version
from fastapi.templating import Jinja2Templates
from fastapi.responses import HTMLResponse
import pathlib

BEARER_AUTH = HTTPBearer()


class SessionLimitedAuth:
    """FastAPI authentication with configurable max concurrent sessions per user."""

    def __init__(
        self,
        app: FastAPI,
        routes: APIRoute | APIWebSocketRoute | List[APIRoute | APIWebSocketRoute],
        username: str | None = None,
        password: str | None = None,
        totp_token: str | None = None,
        session_timeout: int = 300,
        max_sessions: int = 1,
        fallback: models.Fallback | None = None,
        custom_logger: logging.Logger | None = None,
    ):
        """Initialize the authentication with session limiting.

        Args:
            app: FastAPI application instance.
            routes: Route(s) to protect with authentication.
            username: Username for authentication.
            password: Password for authentication.
            totp_token: TOTP token for 2FA.
            session_timeout: Session timeout in seconds.
            max_sessions: Maximum concurrent sessions per user.
            fallback: Fallback configuration for redirection.
            custom_logger: Custom logger instance.
        """
        assert (
            isinstance(session_timeout, int) and 29 < session_timeout < 86_401
        ), "Timeout must be an integer between 30 seconds and 24 hours (86_400 seconds)"
        assert max_sessions > 0, "max_sessions must be positive"

        models.env = models.env_loader(
            username=username, password=password, totp_token=totp_token
        )
        assert (
            models.env.username and models.env.password
        ), "Username and password must be provided either as arguments or environment variables"
        assert isinstance(app, FastAPI), "App must be an instance of FastAPI"

        self.app = app
        self.max_sessions = max_sessions
        self.session_manager = get_session_manager()

        if isinstance(routes, list):
            assert len(routes) > 0, "No endpoints to register"
            for route in routes:
                assert isinstance(route, APIRoute) or isinstance(
                    route, APIWebSocketRoute
                ), f"{route} must be an instance of APIRoute or APIWebSocketRoute"
            self.routes = routes
        elif isinstance(routes, APIRoute) or isinstance(routes, APIWebSocketRoute):
            self.routes = [routes]
        else:
            raise ValueError(
                "Routes must be an instance of APIRoute or APIWebSocketRoute or a list of them"
            )

        if fallback:
            assert fallback.path.startswith("/"), "Fallback path must start with '/'"
            models.fallback = fallback
        else:
            models.fallback = models.Fallback()

        # noinspection PyTypeChecker
        self.app.add_exception_handler(
            exc_class_or_status_code=models.RedirectException,
            handler=utils.redirect_exception_handler,
        )

        if custom_logger:
            assert isinstance(
                custom_logger, logging.Logger
            ), "Custom logger must be an instance of logging.Logger"
            logger.CUSTOM_LOGGER = custom_logger
        self.session_timeout = session_timeout

        self._secure()
        logger.CUSTOM_LOGGER.debug("Endpoints registered: %s", len(self.routes))
        if not models.env.totp_token:
            warning = "No TOTP token provided, skipping 2FA. This is not recommended for production use."
            logger.CUSTOM_LOGGER.warning(warning)
            warnings.warn(warning, UserWarning)

    def _verify_auth(
        self,
        request: Request,
        response: Response,
        authorization: HTTPAuthorizationCredentials = Depends(BEARER_AUTH),
    ) -> Dict[str, str]:
        """Verify the authentication credentials and register session with limit enforcement.

        Args:
            request: Request object containing client information.
            response: Response object.
            authorization: Authorization credentials from the request.

        Returns:
            Dict containing the redirect URL to the secure path.
        """
        session_token = utils.verify_login(
            authorization=authorization,
            request=request,
        )
        if destination := request.cookies.get("X-Requested-By"):
            logger.CUSTOM_LOGGER.info(
                "Setting session timeout for %s seconds", self.session_timeout
            )
            expires_at = time.time() + self.session_timeout

            # Register session with session manager (enforces max_sessions)
            terminated_token = self.session_manager.register_session(
                username=models.env.username,
                session_token=session_token,
                client_ip=request.client.host,
                expires_at=expires_at,
            )

            if terminated_token:
                logger.CUSTOM_LOGGER.warning(
                    "Max sessions (%d) reached for user '%s', terminated oldest session",
                    self.max_sessions,
                    models.env.username,
                )

            # Set session_token cookie with a timeout
            response.set_cookie(
                key="session_token",
                value=session_token,
                httponly=True,
                samesite="strict",
                max_age=self.session_timeout,
            )
            models.ws_session.client_auth[request.client.host] = {
                "token": session_token,
                "expires_at": expires_at,
            }
            response.delete_cookie(key="X-Requested-By")
            return {"redirect_url": destination}
        raise HTTPException(
            status_code=status.HTTP_417_EXPECTATION_FAILED,
            detail="Unable to find secure route for the requested path.\n"
            "Missing cookie: 'X-Requested-By'\n"
            "Reload the source page to authenticate.",
        )

    def _verify_session(self, request: Request = None, websocket: WebSocket = None) -> None:
        """Verify session with additional session manager validation.

        Args:
            request: HTTP request object.
            websocket: WebSocket connection object.

        Raises:
            HTTPException: If the session is invalid or expired.
        """
        # First run standard uiauth session verification
        if request:
            client_host = request.client.host
            session_token = request.cookies.get("session_token")
        elif websocket:
            client_host = websocket.client.host
            session_token = websocket.cookies.get("session_token")
        else:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Request or WebSocket connection is required for session check.",
            )

        stored = models.ws_session.client_auth.get(client_host, {})
        if (
            stored.get("token")
            and session_token
            and secrets.compare_digest(session_token, stored["token"])
        ):
            if time.time() < stored["expires_at"]:
                # Additional check: verify session is still valid in session manager
                if not self.session_manager.is_session_valid(models.env.username, session_token):
                    logger.CUSTOM_LOGGER.warning(
                        "Session no longer valid in session manager for host: %s",
                        client_host,
                    )
                    models.ws_session.client_auth.pop(client_host, None)
                    raise models.RedirectException(
                        source=request.url.path if request else websocket.url.path,
                        destination=enums.APIEndpoints.fastapi_login,
                    )
                logger.CUSTOM_LOGGER.debug(
                    "Session is valid for host: %s; requesting: %s",
                    client_host,
                    request.url.path if request else websocket.url.path,
                )
                return
            models.ws_session.client_auth.pop(client_host, None)
            self.session_manager.unregister_session(models.env.username, stored["token"])
            logger.CUSTOM_LOGGER.warning(
                "Session expired for host: %s; requesting: %s",
                client_host,
                request.url.path if request else websocket.url.path,
            )
            raise models.RedirectException(
                source=request.url.path if request else websocket.url.path,
                destination=enums.APIEndpoints.fastapi_login,
            )
        elif not session_token:
            logger.CUSTOM_LOGGER.warning(
                "Session is invalid or expired for host: %s; requesting: %s",
                client_host,
                request.url.path if request else websocket.url.path,
            )
            raise models.RedirectException(
                source=request.url.path if request else websocket.url.path,
                destination=enums.APIEndpoints.fastapi_login,
            )
        else:
            logger.CUSTOM_LOGGER.warning(
                "Session token mismatch for host: %s. Expected: %s, Received: %s",
                client_host,
                stored.get("token", "None"),
                session_token,
            )
            raise models.RedirectException(
                source=request.url.path if request else websocket.url.path,
                destination=enums.APIEndpoints.fastapi_session,
            )

    def _secure(self) -> None:
        """Create the login and verification routes for the APIAuthenticator."""
        login_route = APIRoute(
            path=enums.APIEndpoints.fastapi_login,
            endpoint=endpoints.login,
            methods=["GET"],
            include_in_schema=False,
        )
        logout_route = APIRoute(
            path=enums.APIEndpoints.fastapi_logout,
            endpoint=lambda request: _logout_endpoint(request, self),
            methods=["GET"],
            include_in_schema=False,
        )
        error_route = APIRoute(
            path=enums.APIEndpoints.fastapi_error,
            endpoint=endpoints.error,
            methods=["GET"],
            include_in_schema=False,
        )
        session_route = APIRoute(
            path=enums.APIEndpoints.fastapi_session,
            endpoint=endpoints.session,
            methods=["GET"],
            include_in_schema=False,
        )
        verify_route = APIRoute(
            path=enums.APIEndpoints.fastapi_verify_login,
            endpoint=self._verify_auth,
            methods=["POST"],
            include_in_schema=False,
        )
        protected_paths = {route.path for route in self.routes}
        conflicting = [
            route
            for route in self.app.routes
            if isinstance(route, (APIRoute, APIWebSocketRoute))
            and route.path in protected_paths
        ]
        for existing in conflicting:
            logger.CUSTOM_LOGGER.warning(
                "Route %s already registered in the app, removing and re-registering with authentication",
                existing.path,
            )
            self.app.routes.remove(existing)
        for route in self.routes:
            kwargs = {
                name: getattr(route, name)
                for name in inspect.signature(route.__class__.__init__).parameters
                if name != "self" and hasattr(route, name)
            }
            kwargs["dependencies"] = list(route.dependencies) + [
                Depends(self._verify_session)
            ]
            secure_route = route.__class__(**kwargs)
            self.app.routes.append(secure_route)
        self.app.routes.extend(
            [login_route, logout_route, session_route, verify_route, error_route]
        )


def _logout_endpoint(request: Request, session_manager: SessionLimitedAuth) -> HTMLResponse:
    """Custom logout endpoint that clears session from both uiauth and session manager."""
    try:
        utils.verify_session(request)
    except (models.RedirectException, HTTPException):
        logger.CUSTOM_LOGGER.warning("Invalid session during logout")
        return endpoints.session(request)

    # Get session token and clear from session manager
    session_token = request.cookies.get("session_token")
    client_host = request.client.host
    if session_token:
        session_manager.session_manager.unregister_session(models.env.username, session_token)

    # Also clear from uiauth
    utils.clear_session(client_host)

    return utils.deauthorize(
        models.templates.TemplateResponse(
            name="logout.html",
            request=request,
            context={
                "request": request,
                "detail": "You have been successfully logged out.",
                "version": f"v{version}",
            },
        ),
    )


def protect(
    app: FastAPI,
    routes: APIRoute | APIWebSocketRoute | List[APIRoute | APIWebSocketRoute],
    username: str | None = None,
    password: str | None = None,
    totp_token: str | None = None,
    session_timeout: int = 300,
    max_sessions: int = 1,
    fallback: models.Fallback | None = None,
    custom_logger: logging.Logger | None = None,
) -> SessionLimitedAuth:
    """Protect FastAPI routes with authentication and session limiting.

    This is a drop-in replacement for uiauth.protect that adds max_sessions support.

    Args:
        app: FastAPI application instance.
        routes: Route(s) to protect.
        username: Username for authentication.
        password: Password for authentication.
        totp_token: TOTP token for 2FA.
        session_timeout: Session timeout in seconds.
        max_sessions: Maximum concurrent sessions per user (default 1).
        fallback: Fallback configuration for redirection.
        custom_logger: Custom logger instance.

    Returns:
        SessionLimitedAuth instance.
    """
    return SessionLimitedAuth(
        app=app,
        routes=routes,
        username=username,
        password=password,
        totp_token=totp_token,
        session_timeout=session_timeout,
        max_sessions=max_sessions,
        fallback=fallback,
        custom_logger=custom_logger,
    )