# CLAUDE.md - AI Assistant Guide for BirdFeeder

> Last Updated: 2026-01-01
> Repository: alejramirez33/BirdFeeder

This document provides comprehensive guidance for AI assistants working on the BirdFeeder project. It covers codebase structure, development workflows, conventions, and best practices.

---

## Table of Contents

1. [Project Overview](#project-overview)
2. [Repository Structure](#repository-structure)
3. [Development Environment](#development-environment)
4. [Development Workflow](#development-workflow)
5. [Code Conventions](#code-conventions)
6. [Testing Guidelines](#testing-guidelines)
7. [Git Workflow](#git-workflow)
8. [AI Assistant Best Practices](#ai-assistant-best-practices)
9. [Common Tasks](#common-tasks)
10. [Troubleshooting](#troubleshooting)

---

## Project Overview

### Purpose
BirdFeeder - [Add project description here as it develops]

### Key Technologies
- [To be documented as stack is established]

### Project Goals
- [To be documented]

---

## Repository Structure

```
BirdFeeder/
├── .git/                   # Git repository data
├── CLAUDE.md              # This file - AI assistant guide
├── README.md              # [To be created] Project documentation
├── src/                   # [To be created] Source code
├── tests/                 # [To be created] Test files
├── docs/                  # [To be created] Documentation
└── [Other directories as project develops]
```

### Key Directories (Update as created)

**`/src`** - Main source code directory
- Purpose: Contains all application source code
- Structure: [Document as created]

**`/tests`** - Test suite
- Purpose: All test files and test utilities
- Structure: Should mirror /src structure

**`/docs`** - Additional documentation
- Purpose: Detailed documentation beyond README

---

## Development Environment

### Prerequisites
[Document required software, versions, and tools as project is set up]

Example:
- Node.js: [version]
- npm/yarn: [version]
- Other dependencies: [list]

### Setup Instructions

```bash
# Clone the repository
git clone [repository-url]
cd BirdFeeder

# [Add setup commands as they're established]
# npm install
# cp .env.example .env
# etc.
```

### Environment Variables
[Document required environment variables as they're added]

---

## Development Workflow

### Branch Strategy

**Main Branch:** [To be determined - typically `main` or `master`]
- Protected branch
- Requires PR review before merging
- Always in deployable state

**Feature Branches:** `claude/claude-md-[session-id]` or `feature/[feature-name]`
- Branch from main for new features
- Use descriptive names
- Delete after merging

**Naming Conventions:**
- Features: `feature/descriptive-name`
- Bug fixes: `fix/issue-description`
- AI Sessions: `claude/claude-md-[session-id]`

### Pull Request Process

1. **Create Feature Branch**
   ```bash
   git checkout -b feature/my-feature
   ```

2. **Make Changes**
   - Follow code conventions
   - Write tests
   - Update documentation

3. **Commit Changes**
   ```bash
   git add .
   git commit -m "feat: descriptive commit message"
   ```

4. **Push and Create PR**
   ```bash
   git push -u origin feature/my-feature
   # Create PR via GitHub UI or gh CLI
   ```

5. **Address Review Comments**
   - Make requested changes
   - Push additional commits
   - Mark conversations as resolved

---

## Code Conventions

### General Principles

1. **Clarity over Cleverness**
   - Write code that's easy to understand
   - Use descriptive names for variables and functions
   - Add comments only when logic isn't self-evident

2. **Consistency**
   - Follow established patterns in the codebase
   - Use the same style as surrounding code
   - Don't mix different approaches

3. **Simplicity**
   - Avoid over-engineering
   - Don't add features not explicitly requested
   - Keep abstractions minimal

### File Naming
[Document conventions as they're established]

Example:
- Components: PascalCase (e.g., `UserProfile.tsx`)
- Utilities: camelCase (e.g., `formatDate.js`)
- Constants: UPPER_SNAKE_CASE (e.g., `API_ENDPOINTS.js`)

### Code Style
[Document specific style guidelines as they're established]

Example:
- Indentation: 2 spaces
- Quotes: Single quotes for strings
- Semicolons: Required
- Line length: 100 characters max

### Documentation Standards

**Inline Comments:**
- Use sparingly, only when logic is complex
- Explain "why" not "what"
- Keep comments up-to-date

**Function Documentation:**
```javascript
/**
 * [Document function documentation style as it's established]
 * @param {Type} paramName - Description
 * @returns {Type} Description
 */
```

---

## Testing Guidelines

### Test Structure
[Document test organization as testing is set up]

### Running Tests
```bash
# [Add test commands as they're established]
# npm test
# npm run test:watch
# npm run test:coverage
```

### Writing Tests

**Principles:**
- Test behavior, not implementation
- Write descriptive test names
- Keep tests isolated and independent
- Aim for high coverage of critical paths

**Example Structure:**
```javascript
// [Add example test structure as testing framework is chosen]
describe('Feature', () => {
  it('should behave in expected way', () => {
    // Arrange
    // Act
    // Assert
  });
});
```

---

## Git Workflow

### Commit Message Convention

Follow [Conventional Commits](https://www.conventionalcommits.org/):

```
<type>(<scope>): <subject>

<body>

<footer>
```

**Types:**
- `feat`: New feature
- `fix`: Bug fix
- `docs`: Documentation changes
- `style`: Code style changes (formatting, etc.)
- `refactor`: Code refactoring
- `test`: Adding or updating tests
- `chore`: Maintenance tasks

**Examples:**
```
feat(auth): add user authentication
fix(api): resolve rate limiting issue
docs: update README with setup instructions
```

### Best Practices

1. **Atomic Commits**
   - Each commit should represent one logical change
   - Keep commits small and focused

2. **Commit Frequency**
   - Commit often to save progress
   - Don't wait to commit everything at once

3. **Push Discipline**
   - Push to designated feature branch
   - Never force push to shared branches
   - Use `git push -u origin <branch-name>`

---

## AI Assistant Best Practices

### When Starting Work

1. **Read First**
   - Always read files before editing them
   - Understand existing patterns and conventions
   - Check for similar implementations

2. **Plan Complex Changes**
   - Use TodoWrite for multi-step tasks
   - Break down large features into smaller tasks
   - Track progress visibly

3. **Explore Thoughtfully**
   - Use Task tool with Explore agent for codebase exploration
   - Search for existing implementations before creating new ones
   - Understand architecture before making changes

### During Implementation

1. **Follow Existing Patterns**
   - Match the style of surrounding code
   - Use existing utilities and helpers
   - Don't introduce new patterns without discussion

2. **Avoid Over-Engineering**
   - Implement exactly what's requested
   - Don't add "nice-to-have" features
   - Keep solutions simple
   - No premature optimization

3. **Security First**
   - Check for OWASP Top 10 vulnerabilities
   - Validate input at system boundaries
   - Avoid command injection, XSS, SQL injection
   - Use parameterized queries

4. **Handle Errors Appropriately**
   - Only add error handling where needed
   - Don't catch errors that should propagate
   - Validate at system boundaries, not internally

### Code Quality Standards

**DO:**
- Write clean, readable code
- Use descriptive variable names
- Add tests for new functionality
- Update documentation when changing behavior
- Remove unused code completely
- Follow established conventions

**DON'T:**
- Add features not explicitly requested
- Refactor code unless asked
- Add unnecessary comments or docstrings
- Create premature abstractions
- Add backwards-compatibility hacks
- Rename unused variables to `_var`
- Leave `// removed` comments

### Communication

1. **Be Concise**
   - Keep responses short and focused
   - Avoid unnecessary explanations
   - Use markdown for formatting

2. **No Emojis**
   - Don't use emojis unless explicitly requested
   - Keep communication professional

3. **Show Progress**
   - Update todos as tasks complete
   - Reference code locations: `file:line`
   - Explain decisions when non-obvious

### Tool Usage

1. **Parallel Execution**
   - Run independent commands in parallel
   - Use multiple tool calls in one message when possible
   - Sequential only when dependencies exist

2. **Specialized Tools**
   - Read: For reading files (not cat)
   - Edit: For editing files (not sed/awk)
   - Write: For creating files (not echo/heredoc)
   - Grep: For searching content (not grep command)
   - Glob: For finding files (not find command)
   - Bash: Only for actual shell commands

3. **Task Tool**
   - Use Explore agent for codebase exploration
   - Use for complex multi-step research
   - Don't use for simple file reads

---

## Common Tasks

### Adding a New Feature

1. Create feature branch
2. Use TodoWrite to plan implementation
3. Read relevant existing code
4. Implement following existing patterns
5. Add tests
6. Update documentation
7. Commit and push
8. Create pull request

### Fixing a Bug

1. Reproduce the issue
2. Locate the problematic code
3. Understand the root cause
4. Implement minimal fix
5. Add test to prevent regression
6. Commit and push

### Refactoring Code

1. **Only when explicitly requested**
2. Ensure tests exist first
3. Make small, incremental changes
4. Run tests after each change
5. Don't combine refactoring with features

### Updating Documentation

1. Keep documentation in sync with code
2. Update relevant sections only
3. Be clear and concise
4. Include examples when helpful

---

## Troubleshooting

### Common Issues

**Git Push Failures:**
- Ensure branch name starts with `claude/` and includes session ID
- Use `git push -u origin <branch-name>`
- Retry with exponential backoff for network errors (2s, 4s, 8s, 16s)

**Test Failures:**
- Read test output carefully
- Fix root cause, not symptoms
- Don't mark tasks complete with failing tests

**Build Errors:**
- Check dependency versions
- Review error messages thoroughly
- Look for similar issues in commit history

### Getting Help

- Check this CLAUDE.md file first
- Review README.md for project-specific guidance
- Search existing code for patterns
- Consult git history for context

---

## Updating This Document

This file should be updated when:
- Project structure changes significantly
- New conventions are established
- New tools or frameworks are added
- Development workflow changes
- Common issues are discovered

**Update Process:**
1. Make changes to reflect current state
2. Update "Last Updated" date at top
3. Document what changed in commit message
4. Keep this file as single source of truth for AI assistants

---

## Quick Reference

### Essential Commands
```bash
# [Add common commands as project develops]
```

### File Locations
- Main entry point: [To be documented]
- Configuration: [To be documented]
- Tests: [To be documented]

### Key Contacts
[Add maintainers and key contacts as project grows]

---

## Notes for Future AI Assistants

This repository is currently in its initial state. As you work on it:

1. **Document as you go** - Update this file when you add new structure
2. **Establish patterns** - First implementations set precedents
3. **Be thoughtful** - Early decisions shape the entire project
4. **Keep it simple** - Don't over-engineer the foundation
5. **Test early** - Set up testing infrastructure early in the project

When this repository has more code, update the following sections with specific details:
- Repository Structure (actual directories and their purposes)
- Development Environment (actual dependencies and setup)
- Code Conventions (actual style guide being used)
- Testing Guidelines (actual test framework and patterns)
- Common Tasks (actual commands and workflows)

---

**Remember:** This document exists to make your work easier and more consistent. Keep it updated, follow its guidelines, and improve it as the project evolves.
