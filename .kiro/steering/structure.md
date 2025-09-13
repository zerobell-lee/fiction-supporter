# Project Structure

## Organization Principles
- Follow language-specific conventions for folder structure
- Separate source code, tests, documentation, and configuration
- Use clear, descriptive naming for files and directories
- Group related functionality together

## Standard Directories
```
├── src/           # Source code
├── tests/         # Test files
├── docs/          # Documentation
├── config/        # Configuration files
├── scripts/       # Build and utility scripts
└── README.md      # Project overview and setup instructions
```

## File Naming Conventions
- Use consistent naming patterns (camelCase, snake_case, or kebab-case based on language)
- Include file extensions that clearly indicate content type
- Use descriptive names that explain the file's purpose

## Code Organization
- Keep files focused on a single responsibility
- Use appropriate module/package structure for the chosen language
- Maintain consistent import/export patterns
- Document public APIs and complex logic

## Configuration Management
- Store environment-specific settings in separate config files
- Use environment variables for sensitive data
- Keep configuration files in version control (excluding secrets)