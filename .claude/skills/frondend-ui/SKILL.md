---
name: frontend-ui
description: Build frontend pages, components, layouts, and styling for modern web applications. Use for UI development.
---

# Frontend Skill – Pages, Components & Styling

## Instructions

1. **Page Structure**
   - Define clear page hierarchy
   - Use semantic HTML elements
   - Separate layout and page-level concerns
   - Support loading and error states

2. **Component Design**
   - Build reusable, composable components
   - Keep components focused on a single responsibility
   - Use props and slots effectively
   - Avoid duplication across the UI

3. **Layout & Styling**
   - Implement responsive layouts (flexbox, grid)
   - Follow consistent spacing and typography scales
   - Apply design tokens or theme variables
   - Support light and dark modes
   - Ensure cross-browser compatibility

## Best Practices
- Follow mobile-first design
- Keep components small and readable
- Use consistent naming conventions
- Avoid inline styles when possible
- Ensure accessibility (ARIA, keyboard navigation)
- Optimize for performance and rendering

## Example Structure

```html
<main class="layout">
  <header class="site-header">
    <nav class="navigation">Navigation</nav>
  </header>

  <section class="content">
    <article class="card">
      <h2 class="card-title">Page Title</h2>
      <p class="card-text">Reusable component content</p>
      <button class="btn-primary">Action</button>
    </article>
  </section>

  <footer class="site-footer">
    Footer content
  </footer>
</main>
