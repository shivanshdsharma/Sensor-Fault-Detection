from setuptools import setup, find_packages

setup(
    name='sensor-fault-detection',
    version='1.0.0',
    author='Shivansh Sharma',
    description='ML-based sensor fault detection system',
    packages=find_packages(),
    install_requires=[
        'pandas',
        'numpy',
        'matplotlib',
        'seaborn',
        'scikit-learn',
        'streamlit',
        'joblib'
    ]
)