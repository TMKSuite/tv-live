from setuptools import setup, find_packages

with open("README.md", encoding="utf-8") as f:
    long_description = f.read()

setup(
    name="tv-live",
    version="0.1.0",
    description="Stream OHLCV candles and indicators from TradingView — no Desktop app required",
    long_description=long_description,
    long_description_content_type="text/markdown",
    author="TMKSuite",
    url="https://github.com/TMKSuite/tv-live",
    packages=find_packages(),
    install_requires=[
        "websocket-client>=1.8.0",
        "pandas>=2.0.0",
    ],
    python_requires=">=3.10",
    entry_points={
        "console_scripts": [
            "tv-live=tv_live.cli:main",
        ],
    },
    classifiers=[
        "Development Status :: 3 - Alpha",
        "Environment :: Console",
        "Intended Audience :: Financial and Insurance Industry",
        "License :: OSI Approved :: MIT License",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Programming Language :: Python :: 3.12",
        "Programming Language :: Python :: 3.13",
        "Topic :: Office/Business :: Financial :: Investment",
    ],
)
