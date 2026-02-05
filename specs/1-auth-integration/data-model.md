# Data Model: Authentication and Integration for Todo Full-Stack Web Application

## 1. User Entity

### 1.1 Attributes
- **id** (string, required, unique)
  - System-generated unique identifier for the user
  - Format: UUID string
  - Example: "user_abc123def456"

- **email** (string, required, unique)
  - Primary email address for authentication
  - Format: Valid email address
  - Example: "user@example.com"

- **name** (string, optional)
  - Display name for the user
  - Format: String up to 100 characters
  - Example: "John Doe"

- **createdAt** (Date, required)
  - Timestamp when the account was created
  - Format: ISO 8601 date string
  - Example: "2023-01-01T00:00:00.000Z"

- **updatedAt** (Date, required)
  - Timestamp when the account was last updated
  - Format: ISO 8601 date string
  - Example: "2023-01-01T00:00:00.000Z"

- **isActive** (boolean, required)
  - Account status flag
  - Format: Boolean value
  - Example: true

### 1.2 Relationships
- **Tasks**: One-to-many relationship with Task entity
- **Sessions**: One-to-many relationship with Session entity

### 1.3 Validation Rules
- Email must be unique across all users
- Email must match valid email format
- Name must not exceed 100 characters
- isActive defaults to true for new accounts

## 2. Session Entity

### 2.1 Attributes
- **token** (string, required)
  - JWT token string for the session
  - Format: Valid JWT token
  - Example: "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9..."

- **userId** (string, required)
  - Reference to associated user
  - Format: User ID string
  - Example: "user_abc123def456"

- **expiresAt** (Date, required)
  - Expiration time for the token
  - Format: ISO 8601 date string
  - Example: "2023-01-01T01:00:00.000Z"

- **createdAt** (Date, required)
  - Timestamp when the session was created
  - Format: ISO 8601 date string
  - Example: "2023-01-01T00:00:00.000Z"

### 2.2 Relationships
- **User**: Many-to-one relationship with User entity

### 2.3 Validation Rules
- Token must be a valid JWT format
- expiresAt must be in the future
- Session must be associated with an active user

## 3. Authentication Response Entity

### 3.1 Attributes
- **success** (boolean, required)
  - Flag indicating if authentication was successful
  - Format: Boolean value
  - Example: true

- **user** (User, optional)
  - User object if authentication was successful
  - Format: User entity
  - Example: { id: "user_123", email: "user@example.com" }

- **token** (string, optional)
  - JWT token if authentication was successful
  - Format: Valid JWT token
  - Example: "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9..."

- **refreshToken** (string, optional)
  - Refresh token if authentication was successful
  - Format: String token
  - Example: "refresh_token_abc123"

- **error** (object, optional)
  - Error object if authentication failed
  - Format: { message: string, code: string }
  - Example: { message: "Invalid credentials", code: "AUTH_FAILED" }

### 3.2 Validation Rules
- success must be true when user/token present
- success must be false when error present
- user and token should be present together on success
- error must contain both message and code on failure

## 4. Token Claims Structure

### 4.1 JWT Payload Claims
- **sub** (string, required)
  - Subject (user identifier)
  - Example: "user_abc123def456"

- **exp** (number, required)
  - Expiration time (Unix timestamp)
  - Example: 1672531200

- **iat** (number, required)
  - Issued at time (Unix timestamp)
  - Example: 1672527600

- **email** (string, required)
  - User's email address
  - Example: "user@example.com"

- **name** (string, optional)
  - User's display name
  - Example: "John Doe"

### 4.2 Validation Rules
- exp must be in the future
- sub must match a valid user ID
- All required claims must be present
- Token signature must be valid

## 5. API Request/Response Models

### 5.1 Registration Request
- **email** (string, required)
- **password** (string, required)
- **name** (string, optional)

### 5.2 Login Request
- **email** (string, required)
- **password** (string, required)

### 5.3 Authentication Header
- **Authorization** (string, required)
- Format: "Bearer {jwt_token}"
- Example: "Bearer eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9..."