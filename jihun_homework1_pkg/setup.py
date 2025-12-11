from setuptools import find_packages, setup

package_name = 'jihun_homework1_pkg'

setup(
    name=package_name,
    version='0.0.0',
    packages=['jihun_homework1_pkg'],
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='mjh',
    maintainer_email='phc06@github.com',
    description='TODO: Package description',
    license='TODO: License declaration',
    tests_require=['pytest'],
    entry_points={
    'console_scripts': [
        'JihunPublisher = jihun_homework1_pkg.JihunPublisher:main',
        'JihunSubscriber = jihun_homework1_pkg.JihunSubscriber:main',
    ],
},

)
