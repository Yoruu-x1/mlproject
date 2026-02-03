from setuptools import find_packages, setup



setup(
name = 'MLproject',
version=0.01,
author='Brandon',
author_email='brandonww007@gmail.com',
packages = find_packages(),
install_requires = get_requirements('requirements.txt')
)
