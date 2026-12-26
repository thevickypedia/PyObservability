"""Session manager for enforcing max concurrent sessions per user."""

import time
from typing import Dict, Optional

from pyobservability.config import settings
from uiauth import models as uiauth_models


class SessionManager:
    """Manages user sessions with configurable max concurrent sessions per user."""

    def __init__(self, max_sessions: int = 1):
        """Initialize the session manager.

        Args:
            max_sessions: Maximum number of concurrent sessions allowed per user.
        """
        self.max_sessions = max_sessions
        # Track sessions by username: {username: {session_token: {ip, expires_at, created_at}}}
        self._user_sessions: Dict[str, Dict[str, Dict]] = {}

    def register_session(self, username: str, session_token: str, client_ip: str, expires_at: float) -> Optional[str]:
        """Register a new session for a user.

        If the user exceeds max_sessions, the oldest session is terminated.

        Args:
            username: The username.
            session_token: The session token.
            client_ip: The client IP address.
            expires_at: Session expiration timestamp.

        Returns:
            The session_token of the terminated session, if any.
        """
        if username not in self._user_sessions:
            self._user_sessions[username] = {}

        user_sessions = self._user_sessions[username]

        # Clean up expired sessions first
        self._cleanup_expired(username)

        terminated_token = None
        # Check if we need to evict an old session
        if len(user_sessions) >= self.max_sessions:
            # Find the oldest session
            oldest_token = min(user_sessions.keys(), key=lambda t: user_sessions[t]["created_at"])
            terminated = user_sessions.pop(oldest_token)
            terminated_token = oldest_token
            # Also remove from uiauth's client_auth if it's from the same IP
            if terminated["ip"] in uiauth_models.ws_session.client_auth:
                if uiauth_models.ws_session.client_auth[terminated["ip"]].get("token") == oldest_token:
                    uiauth_models.ws_session.client_auth.pop(terminated["ip"], None)

        # Register the new session
        user_sessions[session_token] = {
            "ip": client_ip,
            "expires_at": expires_at,
            "created_at": time.time(),
        }
        return terminated_token

    def unregister_session(self, username: str, session_token: str) -> None:
        """Unregister a session for a user.

        Args:
            username: The username.
            session_token: The session token to remove.
        """
        if username in self._user_sessions:
            self._user_sessions[username].pop(session_token, None)
            if not self._user_sessions[username]:
                del self._user_sessions[username]

    def _cleanup_expired(self, username: str) -> None:
        """Remove expired sessions for a user."""
        if username not in self._user_sessions:
            return
        now = time.time()
        user_sessions = self._user_sessions[username]
        expired = [token for token, data in user_sessions.items() if data["expires_at"] <= now]
        for token in expired:
            user_sessions.pop(token, None)

    def get_active_count(self, username: str) -> int:
        """Get the number of active sessions for a user.

        Args:
            username: The username.

        Returns:
            Number of active (non-expired) sessions.
        """
        self._cleanup_expired(username)
        return len(self._user_sessions.get(username, {}))

    def is_session_valid(self, username: str, session_token: str) -> bool:
        """Check if a session is valid and active.

        Args:
            username: The username.
            session_token: The session token.

        Returns:
            True if session is valid and active.
        """
        self._cleanup_expired(username)
        if username not in self._user_sessions:
            return False
        session = self._user_sessions[username].get(session_token)
        if not session:
            return False
        return time.time() < session["expires_at"]


# Global session manager instance
session_manager: Optional[SessionManager] = None


def get_session_manager() -> SessionManager:
    """Get or create the global session manager."""
    global session_manager
    if session_manager is None:
        session_manager = SessionManager(max_sessions=settings.env.max_sessions)
    return session_manager


def init_session_manager(max_sessions: int) -> SessionManager:
    """Initialize the global session manager with a specific max_sessions value.

    Args:
        max_sessions: Maximum concurrent sessions per user.

    Returns:
        The initialized session manager.
    """
    global session_manager
    session_manager = SessionManager(max_sessions=max_sessions)
    return session_manager