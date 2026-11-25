# ft_package

A sample test package created for the Piscine Python for Data Science.

## Build and install

    pip install -r requirements.txt
    python -m build
    pip install ./dist/ft_package-0.0.1.tar.gz   # or the .whl file

## Usage

    from ft_package import count_in_list

    count_in_list(["toto", "tata", "toto"], "toto")   # 2

## Check

    pip list
    pip show -v ft_package
