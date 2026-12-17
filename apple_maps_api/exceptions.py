class AppleMapsError(Exception):
    """Base exception for all Apple Maps API errors."""


class AppleMapsAuthError(AppleMapsError):
    """Raised when authentication fails (e.g., invalid JWT, expired token)."""


class AppleMapsRequestError(AppleMapsError):
    """Raised when the API returns a client error (4xx besides 429)."""

    def __init__(
        self,
        message: str,
        status_code: int | None = None,
        response: object = None,
    ) -> None:
        super().__init__(message)
        self.status_code = status_code
        self.response = response


class AppleMapsRateLimitError(AppleMapsRequestError):
    """Raised when the API returns a 429 Too Many Requests error."""


class AppleMapsServerError(AppleMapsError):
    """Raised when the API returns a 5xx server error."""

    def __init__(
        self,
        message: str,
        status_code: int | None = None,
        response: object = None,
    ) -> None:
        super().__init__(message)
        self.status_code = status_code
        self.response = response
