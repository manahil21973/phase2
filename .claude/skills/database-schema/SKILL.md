---
name: database-schema
description: Design robust database schemas, create tables, and manage migrations safely. Use for backend and data-layer development.
---

# Database Skill – Schema Design & Migrations

## Instructions

1. **Schema Design**
   - Identify core entities and relationships
   - Normalize tables (avoid unnecessary duplication)
   - Choose appropriate data types
   - Define primary keys and foreign keys
   - Plan for scalability and future changes

2. **Table Creation**
   - Use clear, consistent naming conventions
   - Add indexes for frequently queried columns
   - Enforce constraints (NOT NULL, UNIQUE, CHECK)
   - Define cascade rules for relationships where appropriate

3. **Migrations**
   - Create reversible migrations (up & down)
   - Never edit existing migrations in production
   - Keep migrations small and focused
   - Version schema changes clearly
   - Test migrations on staging before production

## Best Practices
- Prefer explicit schemas over implicit behavior
- Avoid over-indexing
- Use timestamps (`created_at`, `updated_at`)
- Never store derived data unless justified
- Document schema decisions
- Plan rollback strategies before deploying migrations

## Example Structure

```sql
-- users table
CREATE TABLE users (
  id UUID PRIMARY KEY,
  email VARCHAR(255) UNIQUE NOT NULL,
  password_hash TEXT NOT NULL,
  created_at TIMESTAMP NOT NULL DEFAULT NOW(),
  updated_at TIMESTAMP NOT NULL DEFAULT NOW()
);

-- posts table
CREATE TABLE posts (
  id UUID PRIMARY KEY,
  user_id UUID NOT NULL,
  title VARCHAR(255) NOT NULL,
  body TEXT,
  created_at TIMESTAMP NOT NULL DEFAULT NOW(),
  FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
);
