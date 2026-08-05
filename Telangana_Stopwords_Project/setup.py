from setuptools import setup, find_packages

setup(
    name="telstop",
    version="1.0.0",
    author="Dileep Somanapalli",
    author_email="your_email@example.com",
    description="A Telangana Regional Stopword Library for NLP",
    long_description=open("README.md", encoding="utf-8").read(),
    long_description_content_type="text/markdown",
    packages=find_packages(),
    include_package_data=True,
    package_data={
        "telstop": ["stopwords/*.txt"],
    },
    install_requires=[],
    python_requires=">=3.8",
)