from setuptools import setup, find_packages

setup(
    name="DataAnalyser",
    version="0.1.0",
    packages=find_packages(),
    install_requires=[
        "streamlit",
        "pandas",
        "altair",
        "openpyxl",
    ],
    entry_points={
        "console_scripts": [
            "DataAnalyser=app.DataAnalyser:main"
        ]
    }
)
