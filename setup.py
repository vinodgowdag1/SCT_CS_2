from setuptools import setup, find_packages

setup(
    name="pixel-encryptor",
    version="1.0.0",
    description="A Python tool for image encryption using pixel manipulation techniques.",
    author="Vinod Gowda G",
    url="https://github.com/vinodgowda/image-encryption-tool",
    packages=find_packages(where="src"),
    package_dir={"": "src"},
    python_requires=">=3.8",
    install_requires=[
        "pillow>=9.0.0",
        "numpy>=1.21.0",
    ],
    entry_points={
        "console_scripts": [
            "pixel-encrypt=pixel_encryptor.cli:main",
            "pixel-gui=pixel_encryptor.gui:launch_gui",
            "pixel-web=pixel_encryptor.web:run_localhost_server",
        ],
    },
    classifiers=[
        "Programming Language :: Python :: 3",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
        "Topic :: Security :: Cryptography",
    ],
)
