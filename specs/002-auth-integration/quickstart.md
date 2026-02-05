# Quickstart Guide: Authentication Implementation

## Overview
This guide provides a step-by-step approach to implementing the authentication system for the Todo Full-Stack Web Application using Better Auth and JWT tokens.

## Prerequisites
- Node.js (v16 or higher) for frontend
- Python (v3.11 or higher) for backend
- Better Auth account/configured
- Understanding of JWT authentication concepts
- Basic knowledge of React and FastAPI

## Step 1: Backend Setup

### 1.1 Install Dependencies
```bash
pip install fastapi uvicorn python-jose[cryptography] passlib[bcrypt] python-multipart better-exceptions
```

### 1.2 Create the User Model
Create `backend/src/models/user.py`:
```python
from datetime import datetime
from typing import Optional
from pydantic import BaseModel, EmailStr

class UserBase(BaseModel):
    email: EmailStr

class UserCreate(UserBase):
    password: str

class UserUpdate(BaseModel):
    email: Optional[EmailStr] = None

class UserInDB(UserBase):
    id: str
    password_hash: str
    created_at: datetime
    updated_at: datetime
    is_active: bool
    last_login: Optional[datetime] = None
    email_verified: bool = False

class UserPublic(BaseModel):
    id: str
    email: EmailStr
    created_at: datetime
    is_active: bool
    email_verified: bool
```

### 1.3 Create Authentication Service
Create `backend/src/services/auth_service.py`:
```python
from datetime import datetime, timedelta
from typing import Optional
import jwt
from passlib.context import CryptContext
from fastapi import HTTPException, status
from ..models.user import UserInDB
from ..config.settings import SECRET_KEY, ALGORITHM, ACCESS_TOKEN_EXPIRE_MINUTES

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

def verify_password(plain_password: str, hashed_password: str) -> bool:
    return pwd_context.verify(plain_password, hashed_password)

def get_password_hash(password: str) -> str:
    return pwd_context.hash(password)

def create_access_token(data: dict, expires_delta: Optional[timedelta] = None):
    to_encode = data.copy()
    if expires_delta:
        expire = datetime.utcnow() + expires_delta
    else:
        expire = datetime.utcnow() + timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)

    to_encode.update({"exp": expire})
    encoded_jwt = jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)
    return encoded_jwt

def authenticate_user(user: UserInDB, password: str) -> bool:
    if not verify_password(password, user.password_hash):
        return False
    return True
```

### 1.4 Create Authentication Endpoints
Create `backend/src/api/auth.py`:
```python
from datetime import timedelta
from fastapi import APIRouter, Depends, HTTPException, status, Request
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
import jwt
from ..models.user import UserCreate, UserInDB
from ..services.auth_service import authenticate_user, get_password_hash, create_access_token
from ..config.settings import SECRET_KEY, ALGORITHM, ACCESS_TOKEN_EXPIRE_MINUTES
from ..services.user_service import UserService

router = APIRouter()
security = HTTPBearer()

@router.post("/register")
async def register(user_data: UserCreate):
    # Implementation for user registration
    pass

@router.post("/login")
async def login(email: str, password: str):
    # Implementation for user login
    pass

@router.post("/logout")
async def logout(credentials: HTTPAuthorizationCredentials = Depends(security)):
    # Implementation for user logout
    pass

@router.get("/me")
async def get_current_user(credentials: HTTPAuthorizationCredentials = Depends(security)):
    # Implementation for getting current user
    pass
```

## Step 2: Frontend Setup

### 2.1 Install Dependencies
```bash
npm install @types/react @types/react-dom axios react-router-dom
```

### 2.2 Create Authentication Context
Create `frontend/src/context/AuthContext.tsx`:
```typescript
import React, { createContext, useContext, useState, useEffect } from 'react';
import { User, LoginCredentials, RegisterData } from '../types/auth';

interface AuthContextType {
  user: User | null;
  login: (credentials: LoginCredentials) => Promise<void>;
  register: (userData: RegisterData) => Promise<void>;
  logout: () => void;
  isAuthenticated: boolean;
}

const AuthContext = createContext<AuthContextType | undefined>(undefined);

export const useAuth = () => {
  const context = useContext(AuthContext);
  if (!context) {
    throw new Error('useAuth must be used within an AuthProvider');
  }
  return context;
};

export const AuthProvider: React.FC<{ children: React.ReactNode }> = ({ children }) => {
  const [user, setUser] = useState<User | null>(null);

  // Implement context logic here
  const value = {
    user,
    login: async (credentials) => { /* implementation */ },
    register: async (userData) => { /* implementation */ },
    logout: () => { /* implementation */ },
    isAuthenticated: !!user
  };

  return (
    <AuthContext.Provider value={value}>
      {children}
    </AuthContext.Provider>
  );
};
```

### 2.3 Create Protected Route Component
Create `frontend/src/components/common/ProtectedRoute.tsx`:
```typescript
import React from 'react';
import { Navigate } from 'react-router-dom';
import { useAuth } from '../../context/AuthContext';

interface ProtectedRouteProps {
  children: React.ReactNode;
}

export const ProtectedRoute: React.FC<ProtectedRouteProps> = ({ children }) => {
  const { isAuthenticated } = useAuth();

  if (!isAuthenticated) {
    return <Navigate to="/login" replace />;
  }

  return <>{children}</>;
};
```

## Step 3: Environment Configuration

### 3.1 Backend Environment Variables
Create `.env` in backend directory:
```
SECRET_KEY=your-super-secret-key-here
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
DATABASE_URL=sqlite:///./todo_app.db
```

### 3.2 Frontend Environment Variables
Create `.env` in frontend directory:
```
REACT_APP_API_BASE_URL=http://localhost:8000
REACT_APP_JWT_SECRET=your-jwt-secret
```

## Step 4: Testing the Implementation

### 4.1 Unit Tests
Create unit tests for authentication services and components.

### 4.2 Integration Tests
Test the complete authentication flow:
1. User registration
2. User login
3. Access to protected routes
4. Token refresh
5. Logout functionality

## Running the Applications

### Backend
```bash
cd backend
uvicorn src.main:app --reload --port 8000
```

### Frontend
```bash
cd frontend
npm start
```

## Next Steps
1. Implement password reset functionality
2. Add email verification
3. Implement role-based access control
4. Add audit logging for security events
5. Set up monitoring and alerting for authentication events