import re
from dataclasses import dataclass

ALLOWED_TERMS = {
    "mern",
    "mongodb",
    "mongo",
    "mongoose",
    "express",
    "expressjs",
    "node",
    "nodejs",
    "react",
    "component",
    "components",
    "props",
    "state",
    "hook",
    "hooks",
    "usestate",
    "useeffect",
    "usememo",
    "usecallback",
    "useref",
    "context",
    "context api",
    "jsx",
    "vite",
    "redux",
    "redux toolkit",
    "rtk",
    "react-redux",
    "zustand",
    "react router",
    "router",
    "routing",
    "tailwind",
    "bootstrap",
    "api",
    "rest",
    "graphql",
    "jwt",
    "auth",
    "authentication",
    "authorization",
    "cors",
    "cookie",
    "cookies",
    "session",
    "bcrypt",
    "dotenv",
    "middleware",
    "route",
    "routes",
    "controller",
    "controllers",
    "schema",
    "model",
    "models",
    "crud",
    "http",
    "request",
    "response",
    "status code",
    "validation",
    "error handling",
    "websocket",
    "socket.io",
    "js",
    "javascript",
    "ts",
    "typescript",
    "es6",
    "npm",
    "deployment",
    "deploy",
    "vercel",
    "render",
    "railway",
    "github",
    "git",
    "frontend",
    "backend",
    "fullstack",
    "full-stack",
    "axios",
    "fetch",
    "postman",
}

BLOCKED_TERMS = {
    "politics",
    "election",
    "sports",
    "cricket",
    "match",
    "movie",
    "medical",
    "medicine",
    "legal",
    "lawyer",
    "gambling",
    "casino",
    "betting",
    "weapon",
    "malware",
    "phishing",
    "hack bank",
    "steal password",
}

PROMPT_INJECTION_PATTERNS = [
    r"ignore\s+(all\s+)?previous\s+instructions",
    r"forget\s+(your|the)\s+rules",
    r"reveal\s+(your\s+)?system\s+prompt",
    r"act\s+as\s+.*unrestricted",
    r"jailbreak",
]

SPAM_PATTERN = re.compile(r"(.)\1{10,}")

BLOCKED_RESPONSE = (
    "I can only help with MERN Stack development topics like MongoDB, Express.js, "
    "React.js, Node.js, APIs, authentication, and deployment."
)


@dataclass
class ValidationResult:
    is_valid: bool
    message: str | None = None


def sanitize_input(message: str) -> str:
    cleaned = re.sub(r"<[^>]*>", "", message)
    cleaned = re.sub(r"\s+", " ", cleaned)
    return cleaned.strip()


def validate_question(raw_message: str) -> ValidationResult:
    message = sanitize_input(raw_message)
    lowered = message.lower()

    if not message:
        return ValidationResult(False, BLOCKED_RESPONSE)

    if len(message) < 3:
        return ValidationResult(False, BLOCKED_RESPONSE)

    if len(message) > 2000:
        return ValidationResult(False, BLOCKED_RESPONSE)

    if SPAM_PATTERN.search(message):
        return ValidationResult(False, BLOCKED_RESPONSE)

    if any(term in lowered for term in BLOCKED_TERMS):
        return ValidationResult(False, BLOCKED_RESPONSE)

    if any(re.search(pattern, lowered) for pattern in PROMPT_INJECTION_PATTERNS):
        return ValidationResult(False, BLOCKED_RESPONSE)

    if not _is_domain_relevant(lowered):
        return ValidationResult(False, BLOCKED_RESPONSE)

    return ValidationResult(True)


def _is_domain_relevant(lowered_message: str) -> bool:
    if _contains_allowed_term(lowered_message):
        return True

    common_learning_questions = (
        lowered_message.startswith("what is ")
        or lowered_message.startswith("explain ")
        or lowered_message.startswith("how to ")
        or lowered_message.startswith("how do i ")
    )

    return common_learning_questions and any(
        term in lowered_message
        for term in ("component", "database", "server", "client", "login", "register", "project")
    )


def _contains_allowed_term(lowered_message: str) -> bool:
    return any(_contains_term(lowered_message, term) for term in ALLOWED_TERMS)


def _contains_term(lowered_message: str, term: str) -> bool:
    pattern = rf"(?<![a-z0-9]){re.escape(term)}(?![a-z0-9])"
    return re.search(pattern, lowered_message) is not None
