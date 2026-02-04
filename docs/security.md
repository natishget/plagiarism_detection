# Security

## Authentication

- JWT tokens issued from `/auth/login`.
- Tokens include `sub` (email) and `role` (student).

## Protected Endpoints

- `POST /upload`
- `GET /analysis/{assignment_id}`
- `GET /analysis`

## Token Usage

Clients must send:

```
Authorization: Bearer <token>
```

## Secrets

- Do not commit `.env` to version control.
- Use `.env.example` as a template and rotate any leaked keys.
