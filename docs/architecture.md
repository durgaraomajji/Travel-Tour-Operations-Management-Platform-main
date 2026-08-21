# Architecture

Client → FastAPI Routes → Authentication/Dependencies → Services → Repositories/SQLAlchemy → PostgreSQL/SQLite.

Cross-cutting: JWT, Argon2, validation, CORS, rate limiting, audit logging, notifications, transactions, migrations.
