from setuptools import setup, find_packages

with open("requirements.txt") as f:
	install_requires = f.read().strip().split("\n")

# get version from __version__ variable in account_restriction/__init__.py
from account_restriction import __version__ as version

setup(
	name="account_restriction",
	version=version,
	description="Provision to restrict account from users in ERPNext",
	author="Peniel Technology LLC",
	author_email="sinu@penieltech.com",
	packages=find_packages(),
	zip_safe=False,
	include_package_data=True,
	install_requires=install_requires
)
