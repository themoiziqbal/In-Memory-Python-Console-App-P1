from setuptools import setup, find_packages

setup(
    name="todo-in-memory-console-app",
    version="0.1.0",
    description="Phase I – Todo In-Memory Console Application",
    packages=find_packages(),
    install_requires=[
        "pytest>=7.0.0",
    ],
    python_requires=">=3.11",
)
