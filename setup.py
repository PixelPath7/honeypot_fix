from setuptools import setup, find_packages

setup(
    name="django-admin-honeypot-fixed",
    version="1.0.0",
    packages=find_packages(),
    include_package_data=True,
    install_requires=["django>=4.0"],
    description="Fixed version of django-admin-honeypot compatible with Django 4/5",
    author="Kevin",
    url="https://github.com/<tu_usuario>/django-admin-honeypot-fixed",
    classifiers=[
        "Framework :: Django",
        "Programming Language :: Python :: 3",
    ],
)