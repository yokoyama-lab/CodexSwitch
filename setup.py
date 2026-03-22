from setuptools import setup, find_packages

setup(
    name="cx-switch",
    version="0.1.0",
    author="Yokoyama Lab",
    author_email="noreply@example.com",
    description="Switch authentication profiles via symbolic links",
    long_description=open("README.md").read(),
    long_description_content_type="text/markdown",
    url="https://github.com/yokoyama-lab/CodexSwitch",
    packages=find_packages(),
    classifiers=[
        "Programming Language :: Python :: 3",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
    ],
    python_requires=">=3.6",
    entry_points={
        "console_scripts": [
            "cx-switch=cx_switch.cli:main",
        ],
    },
)
