from setuptools import find_packages, setup

package_name = 'mypkg'

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='ikki',
    maintainer_email='ikki.yama@icloud.com',
<<<<<<< HEAD
    description='a Package for practice',
=======
    description='a package for practice',
>>>>>>> 68499a0 (Initial commit)
    license='BSD-3-Clause',
    extras_require={
        'test': [
            'pytest',
        ],
    },
    entry_points={
<<<<<<< HEAD
        'console_scripts': [
            'talker = mypkg.talker:main' ,
            'listener = mypkg.listener:main' ,
        ],
=======
        'console_scripts':[
            'talker = mypkg.talker:main'
            #'listener = mypkg.listener:main'
            ],
>>>>>>> 68499a0 (Initial commit)
    },
)
