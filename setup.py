from setuptools import setup, find_packages

setup(
    name="simple_toolkit",
    version="1.0.0",
    description="Simple, reusable data processing toolkit",
    author="Dasun Dhananjaya",
    packages=find_packages(exclude=["tests*"]),
    install_requires=["pandas", "openpyxl"],
    python_requires=">=3.8",
)
