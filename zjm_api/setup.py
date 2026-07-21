from setuptools import setup, find_packages

setup(
    name="zjm_api",
    version="1.0.0",
    description="Zalo Api New",
    long_description="Zalo Api New - unofficial Zalo automation library for Python. "
                      "Merged from 4 previous generations (zlapi, zjr_api, rjp_api, jzm_api) "
                      "into a single, maximally feature-complete client with no "
                      "artificial throttling/backpressure limits.",
    long_description_content_type="text/plain",
    author="Luong Minh Hoang",
    author_email="",
    maintainer="Akai",
    maintainer_email="0345982534",
    url="",
    license="Copyright (c) Minh Hoang 2026",
    packages=find_packages(),
    install_requires=[
        "requests",
        "aiohttp",
        "websockets",
        "pycryptodome",
        "attrs",
        "munch",
    ],
    python_requires=">=3.9",
    classifiers=[
        "Programming Language :: Python :: 3",
        "Operating System :: OS Independent",
    ],
)
