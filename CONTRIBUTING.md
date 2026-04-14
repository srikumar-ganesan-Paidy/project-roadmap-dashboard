# Contributing to Project Roadmap Dashboard

Thank you for your interest in contributing to the Project Roadmap Dashboard! This document provides guidelines for contributing to the project.

## Getting Started

1. **Fork the repository** on GitHub
2. **Clone your fork** locally:
   ```bash
   git clone <your-fork-url>
   cd project-roadmap-dashboard
   ```
3. **Set up the development environment**:
   ```bash
   ./scripts/setup.sh  # macOS/Linux
   # or
   scripts\setup.bat   # Windows
   ```

## Development Workflow

### 1. Create a Branch

Create a feature branch for your changes:

```bash
git checkout -b feature/your-feature-name
# or
git checkout -b fix/your-bug-fix
```

Branch naming conventions:
- `feature/` - New features
- `fix/` - Bug fixes
- `docs/` - Documentation updates
- `refactor/` - Code refactoring
- `test/` - Test additions or updates

### 2. Make Your Changes

- Follow PEP 8 style guidelines for Python code
- Add comments for complex logic
- Update documentation if needed
- Test your changes locally

### 3. Test Locally

Before committing, test your changes:

```bash
# Activate virtual environment
source venv/bin/activate  # macOS/Linux
# or
venv\Scripts\activate     # Windows

# Run the app
streamlit run app.py

# Test with example data
# Upload data/examples/example_projects.xlsx and verify functionality
```

### 4. Commit Your Changes

Write clear, descriptive commit messages:

```bash
git add .
git commit -m "Add feature: brief description of what you added"
```

Good commit message examples:
- `Add: Support for CSV file upload`
- `Fix: Date parsing for DD/MM/YYYY format`
- `Update: README with new installation steps`
- `Refactor: Simplify date validation logic`

### 5. Push and Create Pull Request

```bash
git push origin feature/your-feature-name
```

Then create a Pull Request on GitHub with:
- Clear title describing the change
- Description of what changed and why
- Screenshots if UI changes are involved
- Reference any related issues

## Code Style Guidelines

### Python Code

- Follow [PEP 8](https://pep8.org/)
- Use meaningful variable and function names
- Add docstrings for functions:
  ```python
  def my_function(param1, param2):
      """Brief description of function.
      
      Args:
          param1: Description of param1
          param2: Description of param2
          
      Returns:
          Description of return value
      """
      # Implementation
  ```

### Streamlit Best Practices

- Use `@st.cache_data` for data processing functions
- Keep UI logic separate from business logic
- Use columns and containers for layout
- Add helpful error messages

### Comments

- Comment complex logic
- Explain "why" not "what"
- Keep comments up-to-date with code changes

## Adding New Features

When adding new features:

1. **Check existing issues** to avoid duplicate work
2. **Open an issue** to discuss major changes first
3. **Update documentation** (README.md, docstrings)
4. **Add example data** if needed (in `data/examples/`)
5. **Test with different data formats** (Excel, CSV, Jira exports)

## Reporting Bugs

When reporting bugs, include:

1. **Description** of the bug
2. **Steps to reproduce**:
   - What file did you upload?
   - What actions did you take?
   - What was the expected behavior?
   - What actually happened?
3. **Screenshots** if applicable
4. **Environment details**:
   - OS (Windows/macOS/Linux)
   - Python version
   - Streamlit version
5. **Sample data** that reproduces the issue (if possible)

## Feature Requests

Feature requests are welcome! Please:

1. **Check existing issues** first
2. **Describe the feature** clearly
3. **Explain the use case** - why is this useful?
4. **Provide examples** if applicable

## Project Structure

Understanding the project structure:

```
project-roadmap-dashboard/
├── app.py                    # Main Streamlit app - UI and logic
├── assets/                   # Static assets (logos, images)
├── data/examples/            # Example data files
├── scripts/                  # Utility scripts
│   ├── setup.sh             # Development setup
│   ├── create_example.py    # Generate example data
│   └── add_dates_to_jira.py # Process Jira exports
├── deployment/               # Deployment configs
│   ├── Dockerfile           # Docker container
│   └── AWS_DEPLOYMENT.md    # AWS deployment guide
└── .streamlit/              # Streamlit configuration
```

## Key Files to Know

- **app.py**: Main application logic, UI, and data processing
- **requirements.txt**: Python dependencies
- **.streamlit/config.toml**: Streamlit configuration
- **deployment/Dockerfile**: Container configuration

## Questions?

- Open an issue for questions
- Tag with `question` label
- Be specific about what you're trying to accomplish

## Code of Conduct

- Be respectful and inclusive
- Provide constructive feedback
- Help others learn and grow
- Focus on what is best for the community

## License

By contributing, you agree that your contributions will be licensed under the MIT License.

---

Thank you for contributing to Project Roadmap Dashboard! 🎉
