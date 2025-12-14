from setuptools import setup, find_packages

setup(
    name="gest_contact",
    version="1.0.0",
    description="Gestionnaire de contacts avec PostgreSQL",
    author="KheyroW",
    packages=find_packages(),  # Trouve automatiquement database/, repositories/, etc.
    install_requires=[
        "psycopg2-binary>=2.9.6",  # PostgreSQL driver
        "python-dotenv>=1.0.0",
    ],
    extras_require={
        "dev": [
            "pytest>=7.0.0",      # Pour les tests
            "black>=22.0.0",      # Formateur de code (optionnel)
            "flake8>=5.0.0",      # Linter (optionnel)
        ],
    },
    python_requires=">=3.10",
)