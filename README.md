# doa-converter

## Overview
This project provides a simple utility to convert CSV files in the current folder by changing the decimal separator from a dot to a comma. The converted files are exported with a timestamp in their filenames.

## Project Structure
```
doa-converter
├── src
│   ├── doa.py          # Main functionality for converting CSV files
│   └── __init__.py     # Marks the src directory as a Python package
├── build.py            # Script to build the executable
├── requirements.txt     # Lists project dependencies
├── setup.py            # Setup script for the project
├── .gitignore          # Specifies files to ignore in Git
└── README.md           # Project documentation
```

## Installation
To install the required dependencies, run the following command:

```
pip install -r requirements.txt
```

## Building the Executable
To create an executable from the Python script, run the following command:

```
python build.py
```

This will generate an executable file in the specified output directory.

## Usage
Place your CSV files in the current directory and run the executable. The application will convert the files and save them with a new name that includes a timestamp.

## License
This project is licensed under the MIT License.