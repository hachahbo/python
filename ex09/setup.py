from setuptools import setup

setup(
    name="ft_package",
    version="0.0.1",
    description="A sample test package",
    long_description=open("README.md").read(),
    long_description_content_type="text/markdown",
    url="https://github.com/eagle/ft_package",
    author="eagle",
    author_email="eagle@42.fr",
    license="MIT",
    packages=["ft_package"],
    python_requires=">=3.10",
)
