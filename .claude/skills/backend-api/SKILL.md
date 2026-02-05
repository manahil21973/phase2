---
name: backend-api
description: Generate backend routes, handle HTTP requests/responses, and connect application logic to databases. Use for API and server-side development.
---

# Backend Skill – API Routes & Data Handling

## Instructions

1. **Routing**
   - Define clear and RESTful route structures
   - Use proper HTTP methods (GET, POST, PUT, DELETE)
   - Group related routes logically
   - Version APIs when necessary

2. **Request & Response Handling**
   - Validate incoming request data
   - Parse request bodies, params, and headers safely
   - Return consistent response formats (JSON)
   - Use correct HTTP status codes
   - Handle errors gracefully with meaningful messages

3. **Database Connectivity**
   - Establish secure database connections
   - Use ORM or query builders where appropriate
   - Perform CRUD operations efficiently
   - Handle transactions and rollbacks
   - Prevent SQL injection and unsafe queries

## Best Practices
- Keep controllers thin and focused
- Separate routing, business logic, and data access layers
- Never expose sensitive data in responses
- Use environment variables for secrets
- Implement centralized error handling
- Log important events and failures

## Example Structure

```js
// routes/users.js
import express from "express";
import { getUsers, createUser } from "../controllers/users.js";

const router = express.Router();

router.get("/", getUsers);
router.post("/", createUser);

export default router;
