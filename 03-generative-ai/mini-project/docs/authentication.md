# Authentication Guide

Our application uses JWT tokens for authentication.

Every user must log in with a valid username and password.

After successful login, the server generates an access token.

Access tokens expire after 30 minutes.

If a token expires, the user must log in again to receive a new token.

The server validates tokens using a secret signing key.