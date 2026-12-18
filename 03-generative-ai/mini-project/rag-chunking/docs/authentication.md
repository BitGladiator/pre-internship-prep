# Authentication and Session Management

## 1. User Authentication

Authentication verifies the identity of a user before allowing access to an application.

Users typically authenticate using an email address and password. The server validates the supplied credentials against the stored user record.

Passwords should never be stored as plain text. Applications should store securely hashed passwords using an appropriate password-hashing algorithm.

After successful authentication, the server creates an authenticated session or issues access and refresh tokens.

## 2. Access Tokens

An access token is a credential used by a client to access protected application resources.

The client includes the access token in the Authorization header of an HTTP request.

Example:

`Authorization: Bearer access_token_value`

Access tokens usually have a short expiration time. Short-lived tokens reduce the impact of token theft.

When a request contains an expired or invalid access token, the server rejects the request with an unauthorized response.

## 3. Refresh Tokens

A refresh token allows a client to obtain a new access token without requiring the user to enter their password again.

When an access token expires, the client sends its refresh token to the authentication server.

The authentication server validates the refresh token. If it is valid, the server issues a new access token.

Refresh tokens should be stored securely and should have appropriate expiration and revocation policies.

Applications may use refresh-token rotation. In this approach, a refresh token is replaced after use, and the previous token becomes invalid.

## 4. Session Expiration

A session expires when its configured lifetime ends or when the user logs out.

Applications should reject requests that use expired sessions.

The client should handle an unauthorized response by attempting token refresh when appropriate.

If token refresh fails, the user should be redirected to the login page.

## 5. Authentication Security

Applications should use HTTPS to protect credentials and tokens during transmission.

Sensitive tokens should not be written to application logs.

Authentication endpoints should implement rate limiting to reduce brute-force attacks.

Applications should validate token signatures, expiration times, and relevant claims before granting access.

## 6. Common Authentication Problems

An expired access token can cause unauthorized responses.

An invalid refresh token can prevent the client from obtaining a new access token.

Incorrect token storage can cause authentication failures between browser sessions.

A mismatch between client and server clocks can cause unexpected token expiration behavior.

A missing Authorization header can cause protected API requests to fail.