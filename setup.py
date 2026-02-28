import setuptools

setuptools.setup(
    name='signtalk-isl-converter',
    version='1.0.0',
    description='A web-based application to convert Audio Speech and Text to Indian Sign Language animations.',
    author='Athiya Farhanaz',
    url='https://github.com/Athiya-Farhanaz/SignTalk-ISL',
    packages=setuptools.find_packages(),
    install_requires=[
        'django',
        'nltk', 
        'joblib',
        'click',
        'regex',
        'sqlparse',
        'setuptools'
    ],
    python_requires='>=3.7',
)