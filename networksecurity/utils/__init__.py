from setuptools import find_packages,setup
from typing import List


def get_requirements(file_path:str)->List[str]:
    requirements_list:List[str] = []
    try:
        with open('requirements.txt','r') as file:

            lines = file.readlines()

            for line in lines:
                requirement = line.strip()

                if requirement and requirements != '-e .':
                    requirements_list.append(requirement)

            return requirements_list

    except FileNotFoundError:
        print('requirements.txt not found')

    return requirements_list
        
print(get_requirements())
            
