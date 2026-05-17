# Sample Poetry Project

A demonstration Python project showcasing modern Python development practices using Poetry for dependency management. This project includes a simple calculator module with comprehensive unit tests, code formatting, linting, and CI/CD integration.

## 📋 What This Project Does

This project demonstrates:
- **Calculator Module**: Provides basic mathematical operations (add, subtract, multiply, divide) with proper error handling
- **Greeting Function**: A simple function to demonstrate module imports and usage
- **Comprehensive Testing**: Unit tests with pytest including coverage reports
- **Code Quality**: Automated formatting (Black), linting (Flake8), and type checking (mypy)
- **CI/CD Ready**: AWS CodeBuild integration via buildspec.yml for automated builds and deployments

## 🚀 Why Poetry Over Traditional pip?

Poetry offers significant advantages over the traditional pip + requirements.txt approach:

### **Dependency Management**
- 🔒 **Lock File**: `poetry.lock` ensures reproducible builds across all environments (similar to package-lock.json in Node.js)
- 📦 **Dependency Resolution**: Automatically resolves and prevents dependency conflicts
- 🎯 **Separation of Concerns**: Distinguishes between production dependencies and dev dependencies clearly

### **Project Management**
- 📁 **Project Packaging**: Single `pyproject.toml` file for all project metadata (PEP 518 compliant)
- 🏗️ **Build System**: Built-in build and publish capabilities without needing separate tools
- 🌳 **Virtual Environment**: Automatic virtual environment creation and management

### **Developer Experience**
- ⚡ **Faster Workflows**: Simple commands like `poetry add` automatically update both pyproject.toml and lock file
- 🔄 **Version Bumping**: Easy version management with `poetry version`
- 📤 **Publishing**: Direct publishing to PyPI with `poetry publish`

### **Comparison Example**
```bash
# Traditional pip approach
pip install requests
pip freeze > requirements.txt  # Manual step, includes all dependencies
pip install -r requirements.txt

# Poetry approach
poetry add requests  # Automatically updates pyproject.toml and poetry.lock
poetry install       # Installs exact versions from lock file
```

## 🏢 Poetry for Organizations

Poetry provides significant advantages for enterprise and team environments, making it ideal for organizations managing multiple Python projects and teams.

### **Team Collaboration & Consistency**
- 👥 **Standardized Workflows**: All team members use the same commands and processes, reducing onboarding time
- 🔐 **Guaranteed Reproducibility**: Lock files ensure every developer, CI/CD system, and production environment uses identical dependency versions
- 🚫 **Eliminates "Works on My Machine"**: Consistent environments across development, staging, and production
- 📋 **Clear Dependency Tree**: Easily audit what dependencies are used and why (`poetry show --tree`)

### **Security & Compliance**
- 🔍 **Dependency Auditing**: Clear visibility into all transitive dependencies for security scanning
- 📜 **License Management**: Easy to export and review licenses for compliance (`poetry export` with license info)
- 🛡️ **Version Pinning**: Lock file prevents unexpected dependency updates that could introduce vulnerabilities
- 🔄 **Controlled Updates**: Teams can review and test updates before applying them organization-wide

### **Monorepo & Multi-Project Management**
- 📦 **Workspace Support**: Manage multiple related packages in a monorepo structure
- 🔗 **Path Dependencies**: Reference local packages during development (`poetry add ../shared-lib`)
- 🎯 **Optional Dependencies**: Define feature-specific dependencies with extras
- 🏗️ **Private Package Repositories**: Easy configuration for private PyPI servers or Artifactory

### **CI/CD & DevOps**
- ⚡ **Faster Builds**: Caching `.venv` and lock files speeds up CI/CD pipelines significantly
- 🐳 **Docker-Friendly**: Multi-stage builds benefit from dependency caching layers
- 📊 **Deterministic Builds**: Same commit always produces the same build, crucial for rollbacks
- 🔧 **Simplified Scripts**: Fewer steps in build scripts compared to pip + venv setup

### **Cost Efficiency**
- 💰 **Reduced Build Times**: Caching and faster resolution reduce CI/CD costs (fewer compute minutes)
- 🐛 **Fewer Production Issues**: Lock files prevent deployment of incompatible dependencies
- ⏱️ **Developer Productivity**: Less time troubleshooting dependency issues, more time coding
- 📉 **Lower Maintenance Burden**: Simpler dependency management means less DevOps overhead

### **Enterprise Features**
```bash
# Configure private repository
poetry config repositories.private https://pypi.company.com
poetry config http-basic.private username password

# Use private packages
poetry add company-shared-lib --source private

# Export for security scanning
poetry export -f requirements.txt | safety check

# Generate SBOM (Software Bill of Materials)
poetry export --format requirements.txt --output sbom.txt
```

### **Integration with Modern Python Frameworks**

Poetry seamlessly integrates with modern data engineering and ML frameworks:

#### **Hamilton Framework**
[Hamilton](https://github.com/dagworks-inc/hamilton) is a declarative micro-framework for dataflow programming, particularly useful for ML pipelines, data transformations, and feature engineering. Poetry enhances Hamilton-based projects by:

- **Dependency Isolation**: Hamilton projects often have complex ML dependencies (pandas, numpy, scikit-learn, etc.). Poetry's lock file ensures all team members and production systems use compatible versions
- **Plugin Management**: Hamilton supports plugins and extensions. Poetry's extras feature allows defining optional Hamilton drivers or integrations:
  ```bash
  poetry add hamilton pandas numpy
  poetry add --group dev hamilton[visualization]  # Optional visualization extras
  ```
- **Reproducible Data Pipelines**: Data science workflows require exact reproducibility. Poetry ensures the same code produces the same results regardless of when/where it runs
- **Team Collaboration**: Hamilton's DAG-based approach combined with Poetry's consistent environments means data scientists and engineers can confidently share and deploy transforms
- **Version Management**: As Hamilton evolves and adds features, Poetry makes it easy to pin specific versions and update deliberately:
  ```bash
  poetry add "hamilton>=1.30.0,<2.0.0"  # Stay on v1.x
  poetry update hamilton  # Safely update within constraints
  ```

**Example Hamilton + Poetry Project Structure:**
```toml
[tool.poetry.dependencies]
python = "^3.10"
sf-hamilton = "^1.30.0"
pandas = "^2.0.0"
numpy = "^1.24.0"

[tool.poetry.group.dev.dependencies]
hamilton = {extras = ["visualization"], version = "^1.30.0"}
jupyter = "^1.0.0"
pytest = "^8.0.0"

[tool.poetry.group.ml.dependencies]
scikit-learn = "^1.3.0"
xgboost = "^2.0.0"
```

This structure allows:
- Data scientists to install ML dependencies: `poetry install --with ml`
- Developers to work without heavy ML libs: `poetry install`
- CI/CD to install only production deps: `poetry install --only main`

## 📦 Project Structure

```
sample-poetry-project/
├── sample_poetry_project/     # Main package directory
│   ├── __init__.py            # Package initialization with greet() function
│   └── calculator.py          # Calculator module with math operations
├── tests/                     # Test directory
│   ├── __init__.py
│   └── test_calculator.py     # Unit tests for calculator module
├── pyproject.toml             # Poetry configuration and dependencies
├── poetry.lock                # Lock file with exact dependency versions
├── buildspec.yml              # AWS CodeBuild CI/CD configuration
└── README.md                  # This file
```

## 🛠️ Installation

### Prerequisites
- Python 3.10 or higher
- Poetry (install via: `pip install poetry`)

### Install Dependencies
```bash
# Clone or navigate to the project directory
cd sample-poetry-project

# Install all dependencies (including dev dependencies)
poetry install

# This creates a virtual environment and installs:
# - pytest, pytest-cov (testing)
# - black (code formatting)
# - flake8 (linting)
# - mypy (type checking)
```

### Install Production Dependencies Only
```bash
poetry install --no-dev
```

## 💻 Usage

### Using the Calculator Module
```python
from sample_poetry_project.calculator import add, subtract, multiply, divide

# Basic operations
result = add(10, 5)        # 15
result = subtract(10, 5)   # 5
result = multiply(10, 5)   # 50
result = divide(10, 5)     # 2.0

# Error handling
try:
    divide(10, 0)
except ValueError as e:
    print(e)  # "Cannot divide by zero"
```

### Using the Greet Function
```python
from sample_poetry_project import greet

greet("World")  # Prints: Hello, World!
```

### Running Code with Poetry
```bash
# Execute Python code in the Poetry environment
poetry run python -c "from sample_poetry_project import greet; greet('Poetry')"
```

## 🧪 Testing

### Run All Tests
```bash
poetry run pytest
```

### Run Tests with Verbose Output
```bash
poetry run pytest -v
```

### Run Tests with Coverage Report
```bash
poetry run pytest --cov=sample_poetry_project --cov-report=term
```

### Run Tests with HTML Coverage Report
```bash
poetry run pytest --cov=sample_poetry_project --cov-report=html
# Open htmlcov/index.html in your browser
```

### Run Specific Test File
```bash
poetry run pytest tests/test_calculator.py
```

### Run Specific Test Function
```bash
poetry run pytest tests/test_calculator.py::test_add
```

## 🎨 Code Quality

### Format Code with Black
```bash
# Check if code needs formatting
poetry run black --check sample_poetry_project tests

# Auto-format code
poetry run black sample_poetry_project tests
```

### Lint Code with Flake8
```bash
poetry run flake8 sample_poetry_project tests --max-line-length=88 --extend-ignore=E203,W503
```

### Type Check with mypy
```bash
poetry run mypy sample_poetry_project --ignore-missing-imports
```

## 🏗️ Building the Project

### Build Distribution Packages
```bash
poetry build
```
This creates:
- `dist/sample_poetry_project-0.1.0-py3-none-any.whl` (wheel package)
- `dist/sample_poetry_project-0.1.0.tar.gz` (source distribution)

### Bump Version
```bash
poetry version patch  # 0.1.0 -> 0.1.1
poetry version minor  # 0.1.0 -> 0.2.0
poetry version major  # 0.1.0 -> 1.0.0
```

## ☁️ CI/CD with AWS CodeBuild

### About buildspec.yml

The `buildspec.yml` file configures AWS CodeBuild to automatically build, test, and package this project. It defines a complete CI/CD pipeline with four phases:

#### **1. Install Phase**
- Sets up Python 3.10 runtime
- Installs Poetry package manager
- Upgrades pip to latest version

#### **2. Pre-Build Phase**
- Configures Poetry to create virtual environments in the project directory
- Installs all project dependencies from `poetry.lock`

#### **3. Build Phase**
Runs code quality checks:
- **Black**: Verifies code formatting compliance
- **Flake8**: Checks for linting issues and code style
- **mypy**: Performs static type checking
- **Sample Execution**: Runs example code to verify functionality

#### **4. Post-Build Phase**
- Executes all unit tests with pytest
- Generates coverage reports (XML, HTML, terminal)
- Builds distribution packages (.whl and .tar.gz)

### Build Reports & Artifacts

**Reports Generated:**
- `coverage.xml` - Cobertura format for CodeBuild integration
- `htmlcov/` - HTML coverage report for human viewing

**Artifacts Produced:**
- Distribution packages in `dist/` directory
- Coverage reports
- Test results

**Caching:**
- Virtual environment cached in `.venv/` for faster subsequent builds

### Triggering Builds

Configure CodeBuild to trigger on:
- Push to main/master branch
- Pull request creation
- Manual execution

### Local Testing of Build Steps

Test the buildspec locally before pushing:

```bash
# Run all quality checks
poetry run black --check sample_poetry_project tests
poetry run flake8 sample_poetry_project tests --max-line-length=88
poetry run mypy sample_poetry_project --ignore-missing-imports

# Run tests with coverage
poetry run pytest -v --cov=sample_poetry_project --cov-report=term

# Build packages
poetry build
```

## 📚 Common Poetry Commands

```bash
# Add a new dependency
poetry add requests

# Add a dev dependency
poetry add --group dev pytest-mock

# Remove a dependency
poetry remove requests

# Update dependencies
poetry update

# Show installed packages
poetry show

# Show dependency tree
poetry show --tree

# Activate virtual environment
poetry shell

# Run command in virtual environment
poetry run python script.py

# Export requirements.txt (for compatibility)
poetry export -f requirements.txt --output requirements.txt
```

## 🐛 Troubleshooting

### Poetry not found
```bash
pip install poetry
# or
curl -sSL https://install.python-poetry.org | python3 -
```

### Virtual environment issues
```bash
# Remove and recreate virtual environment
poetry env remove python
poetry install
```

### Dependency conflicts
```bash
# Update lock file
poetry lock
poetry install
```

## 📝 License

MIT
