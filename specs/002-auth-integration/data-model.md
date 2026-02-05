# Data Model: Authentication and Integration for Todo Full-Stack Web Application

## Overview
This document defines the data structures and models required for the authentication system, based on the key entities identified in the feature specification.

## User Entity

### Fields
- `id`: String (UUID) - Unique identifier for the user
- `email`: String - User's email address (unique, validated)
- `password_hash`: String - Hashed password using bcrypt or similar
- `created_at`: DateTime - Timestamp when user account was created
- `updated_at`: DateTime - Timestamp when user account was last updated
- `is_active`: Boolean - Whether the account is active/enabled
- `last_login`: DateTime - Timestamp of last successful login
- `email_verified`: Boolean - Whether the email has been verified

### Relationships
- One-to-many with user's todo items (via foreign key in todo model)

### Validation Rules
- Email must be in valid email format
- Email must be unique across all users
- Password must meet minimum strength requirements
- Email cannot be changed without verification process

## JWT Token Entity

### Fields
- `token`: String - The JWT token string
- `user_id`: String (UUID) - Reference to the associated user
- `expires_at`: DateTime - Expiration timestamp
- `issued_at`: DateTime - Issue timestamp
- `type`: String - Token type (e.g., "access", "refresh")
- `revoked`: Boolean - Whether the token has been revoked
- `device_info`: String - Information about the device that requested the token

### Relationships
- Many-to-one with User entity (many tokens per user)

### State Transitions
- Active → Revoked (on logout or admin action)
- Active → Expired (automatically when expires_at is reached)

## Session Entity

### Fields
- `id`: String (UUID) - Unique session identifier
- `user_id`: String (UUID) - Reference to the associated user
- `created_at`: DateTime - Session creation timestamp
- `last_accessed`: DateTime - Last time session was used
- `expires_at`: DateTime - Session expiration timestamp
- `active`: Boolean - Whether session is currently active
- `user_agent`: String - Browser/device information
- `ip_address`: String - IP address of the client

### Relationships
- Many-to-one with User entity
- One-to-many with JWT tokens (one session can generate multiple tokens)

### State Transitions
- Active → Inactive (on logout)
- Active → Expired (automatically when expires_at is reached)

## Authentication Request DTOs

### Registration Request
- `email`: String - User's email address
- `password`: String - User's password (will be hashed)
- `confirm_password`: String - Confirmation of password

### Login Request
- `email`: String - User's email address
- `password`: String - User's password

### Login Response
- `access_token`: String - JWT access token
- `refresh_token`: String - JWT refresh token
- `token_type`: String - Type of token (usually "Bearer")
- `expires_in`: Integer - Number of seconds until token expiration
- `user`: Object - User information (id, email, etc.)

### Token Refresh Request
- `refresh_token`: String - Current refresh token

### Token Refresh Response
- `access_token`: String - New JWT access token
- `token_type`: String - Type of token (usually "Bearer")
- `expires_in`: Integer - Number of seconds until token expiration

## Validation Rules

### Password Requirements
- Minimum length: 8 characters
- At least one uppercase letter
- At least one lowercase letter
- At least one numeric digit
- At least one special character (optional but recommended)

### Email Requirements
- Must follow RFC 5322 standard for email format
- Length must be less than 254 characters
- Must be unique in the system
- Cannot be changed without verification process

### Token Validation
- JWT signature must be valid
- Token must not be expired
- Token must not be revoked
- Token must be of the expected type for the endpoint