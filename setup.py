from setuptools import find_packages, setup


def read(filename):
    with open(filename, encoding='utf-8') as file:
        return file.read()


version = '1.3.0'
docs = f'https://github.com/uburuntu/rawg/blob/v{version}/docs/'

setup(
    name='rawg',
    version=version,
    author='uburuntu',
    author_email='bekbulatov.ramzan@ya.ru',
    url='https://github.com/uburuntu/rawg',
    license='MIT',
    description='Async Python client for the RAWG video games database',
    long_description=read('README.md').replace('](docs/', '](' + docs),
    long_description_content_type="text/markdown",
    project_urls={
        'Documentation': 'https://github.com/uburuntu/rawg#readme',
        'Issues': 'https://github.com/uburuntu/rawg/issues',
        'Changelog': 'https://github.com/uburuntu/rawg/releases',
    },
    packages=find_packages(exclude=["test", "tests"]),
    python_requires='>=3.6',
    install_requires=read('requirements.txt').splitlines(),
    extras_require={'test': read('test-requirements.txt').splitlines()},
    keywords=['RAWG Video Games Database API', 'OpenAPI'],
    classifiers=[
        'Framework :: AsyncIO',
        'Intended Audience :: Developers',
        'Intended Audience :: System Administrators',
        'Programming Language :: Python :: 3',
    ],
)
