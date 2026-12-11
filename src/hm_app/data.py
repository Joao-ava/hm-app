from os.path import abspath
from pathlib import Path

import kagglehub

CURRENT_PATH = Path(abspath(__file__)).parent
DATA_DIR = CURRENT_PATH / '..' / '..' / '.data'

DATA_DIR.mkdir(exist_ok=True)


# Download latest version
def get_data_path():
    if DATA_DIR.glob('*.csv'):
        return DATA_DIR

    kagglehub.login()
    return kagglehub.competition_download(
        'h-and-m-personalized-fashion-recommendations',
        output_dir=DATA_DIR)


if __name__ == '__main__':
    path = get_data_path()
    print("Path to competition files:", path)
