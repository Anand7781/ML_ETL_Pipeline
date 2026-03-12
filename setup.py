from setuptools import find_packages,setup
from typing import List


def get_requirements()->List[str]:
    """
    This function will return the list of requirements
    
    """

    requirement_list:List[str]=[]

    try:
        with open('requirements.txt','r') as file:
            lines = file.readlines()
        # process each line
        for line in lines:
            requirement=line.strip()
            # ignore empty lines and -e .

            if requirement and requirement != "-e .":
                requirement_list.append(requirement)
        
    except FileNotFoundError:
        raise print("requirements.txt not found")

    return requirement_list


print(get_requirements())

setup(
    name="ML_ETL_PipeLine",
    version="0.0.1",
    author="Anand_Katkade",
    packages=find_packages(),
    install_requires=get_requirements(),
)


       