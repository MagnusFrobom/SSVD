from moviepy.editor import VideoFileClip

def compress_video(input_path, output_path, bitrate='500k'):
    video = VideoFileClip(input_path)
    video.write_videofile(output_path, bitrate=bitrate)
