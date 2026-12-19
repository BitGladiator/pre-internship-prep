# Database Guide

Our application uses PostgreSQL as its primary database.

Database connections are managed through a connection pool.

The maximum connection pool size is 20.

If the database connection fails, the application retries the operation.

Database credentials must be stored in environment variables.