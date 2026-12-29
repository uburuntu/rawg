from setuptools import find_packages, setup


def read(filename):
    with open(filename, encoding='utf-8') as file:
        return file.read()


setup(
    name='rawg',
    version='1.2.1',
    author='uburuntu',
    author_email='bekbulatov.ramzan@ya.ru',
    url='https://github.com/uburuntu/rawg',
    description='RAWG.io API Wrapper',
    long_description=read('README.md'),
    long_description_content_type="text/markdown",
    download_url='https://github.com/uburuntu/rawg/archive/master.zip',
    packages=find_packages(exclude=["test", "tests"]),
    python_requires='>=3.6',
    install_requires=read('requirements.txt').splitlines(),
    extras_require={'test': read('test-requirements.txt').splitlines()},
    keywords=['RAWG Video Games Database API', 'OpenAPI'],
    classifiers=[
        'Development Status :: 3 - Alpha',
        'Intended Audience :: Developers',
        'Intended Audience :: System Administrators',
        'Programming Language :: Python :: 3',
    ],
)
