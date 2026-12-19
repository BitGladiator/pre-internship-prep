# Application Deployment and Operations

## 1. Application Deployment

Deployment is the process of releasing an application into an environment where users or other services can access it.

Common environments include development, testing, staging, and production.

Changes should be tested before being released to production.

A deployment process may include building the application, running tests, preparing configuration, and starting the application.

## 2. Environment Variables

Applications often require configuration values such as database URLs, API keys, service endpoints, and runtime settings.

Environment variables allow these values to be configured separately from application source code.

For example:

`DATABASE_URL=postgresql://localhost:5432/app`

Sensitive values such as API keys and database passwords should not be committed to Git repositories.

Applications should use secure secret-management solutions for production credentials.

## 3. Health Checks

A health check determines whether an application or one of its dependencies is functioning correctly.

A basic health endpoint may return an HTTP success response when the application is running.

A readiness check determines whether the application is ready to receive traffic.

A liveness check determines whether the application process is still functioning.

Health checks are useful for container orchestration platforms and deployment systems.

## 4. Logging and Monitoring

Application logs provide information about application events, errors, and operational behavior.

Logs should include useful context such as timestamps, severity levels, and request identifiers.

Monitoring tracks application metrics such as CPU usage, memory usage, request latency, and error rates.

Structured logging makes it easier to search and analyze application events.

Sensitive information, passwords, and access tokens should not be included in logs.

## 5. Deployment Failures

A deployment may fail because of incorrect environment variables, missing dependencies, database migration errors, or application startup problems.

When a deployment fails, engineers should inspect application logs and deployment health checks.

A deployment should not be considered successful merely because the application process started.

The application should also pass readiness checks and basic functional tests.

## 6. Rollback Strategy

A rollback restores a previously working application version when a new release causes serious problems.

A deployment pipeline should preserve the previous stable release so that it can be restored.

Before rolling back, engineers should assess database schema changes and data compatibility.

Some database migrations cannot be safely reversed without additional steps.

After a rollback, engineers should verify application health and monitor error rates.

## 7. Production Best Practices

Applications should use automated tests before deployment.

Configuration should be separated from source code.

Secrets should be stored securely.

Health checks and monitoring should be configured.

Deployment logs should be retained for troubleshooting.

Teams should document release procedures and rollback steps.