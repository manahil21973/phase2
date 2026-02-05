---
name: auth-skill
description: Implement secure user authentication flows including signup, signin, password hashing, JWT handling, and Better Auth integration.
---

# Auth Skill

## Instructions

1. **Signup flow**
   - Validate user input (email, password, required fields)
   - Enforce strong password policies
   - Hash passwords using industry-standard algorithms (bcrypt or argon2)
   - Prevent duplicate account creation
   - Store only hashed credentials

2. **Signin flow**
   - Validate credentials without leaking information
   - Compare passwords using secure hash verification
   - Apply rate limiting or lockout protections
   - Return consistent error messages for failed attempts

3. **Password security**
   - Never store or log plain-text passwords
   - Use unique salts per password
   - Support password reset flows with time-limited tokens
   - Invalidate sessions after password changes

4. **JWT tokens**
   - Generate signed JWT access tokens
   - Use short-lived access tokens and longer-lived refresh tokens
   - Validate token signature, issuer, and expiration on every request
   - Rotate refresh tokens securely
   - Revoke tokens on logout or compromise

5. **Better Auth integration**
   - Configure Better Auth according to official best practices
   - Use Better Auth for session handling and token management where applicable
   - Avoid duplicating authentication logic already handled by Better Auth
   - Ensure compatibility with existing user models

---

## Best Practices
- Follow OWASP authentication and session management guidelines
- Do not implement custom cryptography
- Use environment variables for secrets and keys
- Apply least-privilege access to authenticated users
- Log authentication events without sensitive data
- Handle all errors gracefully and securely

---

## Common Pitfalls to Avoid
- Returning detailed login error messages
- Using long-lived or non-expiring JWTs
- Storing tokens in insecure locations
- Skipping validation for “trusted” inputs
- Mixing authentication logic with unrelated business code

---

## Example Flow (Conceptual)

```text
User Signup
  → Validate input
  → Hash password
  → Store user
  → Issue JWT

User Signin
  → Validate input
  → Verify password
  → Issue JWT + refresh token
  → Establish session
