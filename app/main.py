import click
from .downloader import download_video
from .processor import compress_video
import os

@click.command()
@click.argument('url')
@click.argument('output_path')
def cli(url, output_path):
    temp_output = 'temp_video.mp4'
    download_video(url, temp_output)
    compress_video(temp_output, output_path)
    os.remove(temp_output)

if __name__ == '__main__':
    cli()
