import os

def test_directory_structure():
    assert os.path.exists('app')
    assert os.path.exists('tests')
    assert os.path.isfile('app/__init__.py')
    assert os.path.isfile('tests/__init__.py')

def test_requirements_file():
    with open('requirements.txt', 'r') as f:
        requirements = f.read().splitlines()
    expected_requirements = ['yt-dlp', 'click', 'moviepy', 'pytest']
    for requirement in expected_requirements:
        assert requirement in requirements
