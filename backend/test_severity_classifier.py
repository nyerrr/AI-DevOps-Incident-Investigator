
from app.services.severity_classifier import classify_error


def test_classify_errors():
    test_messages = [
        "Database connection failed",
        "Out of memory",
        "Request timed out",
        "Wrong password",
        "Something unexpected happened"
    ]

    for message in test_messages:
        result = classify_error(message)

        print(f"\nMessage: {message}")
        print(f"Type: {result['type']}")
        print(f"Severity: {result['severity']}")


if __name__ == "__main__":
    test_classify_errors()
