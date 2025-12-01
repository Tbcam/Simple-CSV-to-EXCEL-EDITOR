from setuptools import setup, find_packages

setup(
    name='doa-converter',
    version='1.0.0',
    description='A CSV converter that changes decimal separators from dot to comma.',
    author='Your Name',
    author_email='your.email@example.com',
    packages=find_packages(),
    install_requires=[
        # Your script doesn't use pandas, only built-in csv module
    ],
    entry_points={
        'console_scripts': [
            'doa-converter=src.doa:convert_all_csv_in_current_folder',
        ],
    },
)