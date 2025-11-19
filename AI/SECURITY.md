# Security & Production Checklist

- Do not commit real API keys — use environment variables and secrets manager.
- Use service account JSON for Google APIs and store it securely.
- Validate inputs server-side (the FastAPI service uses pydantic).
- Sanitize filenames before saving to Drive.
- Use HTTPS for all external webhooks.
- Limit IPs and use authentication for internal endpoints.
