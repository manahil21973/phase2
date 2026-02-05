# Todo App Frontend

A Next.js frontend application for managing tasks with authentication.

## Features

- User authentication with login and registration
- Task management (Create, Read, Update, Delete)
- Task filtering by status (All, Completed, Pending)
- Responsive design for mobile and desktop
- Toast notifications for user feedback
- Error handling and validation

## Tech Stack

- Next.js 16+ (App Router)
- React 19+
- TypeScript
- Tailwind CSS
- Better Auth for authentication
- Axios for API calls

## Getting Started

### Prerequisites

- Node.js 18+
- npm or yarn

### Installation

1. Install dependencies:
```bash
npm install
```

2. Create a `.env.local` file in the root directory:
```env
NEXT_PUBLIC_API_BASE_URL=http://localhost:3001/api
BETTER_AUTH_SECRET=your-secret-key
```

### Running the Application

```bash
# Run in development mode
npm run dev

# Build for production
npm run build

# Run in production mode
npm start
```

## Project Structure

```
frontend/
├── app/
│   ├── dashboard/          # Authenticated dashboard pages
│   │   ├── layout.tsx      # Dashboard layout with header/sidebar
│   │   ├── page.tsx        # Main dashboard page
│   │   └── create/         # Task creation page
│   │       └── page.tsx
│   ├── login/              # Login page
│   │   └── page.tsx
│   ├── register/           # Registration page
│   │   └── page.tsx
│   └── page.tsx            # Homepage
├── components/             # Reusable components
│   ├── auth/               # Authentication components
│   ├── layout/             # Layout components
│   ├── providers/          # Context providers
│   ├── tasks/              # Task-specific components
│   └── ui/                 # Base UI components
├── lib/                    # Utilities and services
│   ├── api.ts              # API client configuration
│   ├── services/           # API service layers
│   ├── types.ts            # Type definitions
│   ├── validation.ts       # Validation utilities
│   └── utils.ts            # General utilities
└── public/                 # Static assets
```

## API Integration

The application integrates with a backend API for:
- Authentication (login, register, session)
- Task management (CRUD operations)

The API client automatically includes JWT tokens in requests and handles authentication errors.

## Authentication

Authentication is managed through:
- Session context for storing user state
- Protected route component for restricting access
- Automatic token inclusion in API requests
- Redirect to login on session expiration

## Environment Variables

- `NEXT_PUBLIC_API_BASE_URL` - Base URL for the backend API
- `BETTER_AUTH_SECRET` - Secret key for Better Auth
