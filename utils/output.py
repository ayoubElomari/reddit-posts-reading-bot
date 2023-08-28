from moviepy.editor import ImageClip, AudioFileClip, concatenate_videoclips, concatenate_audioclips
from .functionalities import get_new_path
from textwrap import wrap

def output_media(post, export_folder = ""):
    # title media
    title_audio = AudioFileClip(post["audio"])
    title_clip = ImageClip(post["screenshot"], duration=title_audio.duration)

    # Comment Media
    comment_audio = AudioFileClip(post["comment"]["audio"])
    comment_clip = ImageClip(post["comment"]["screenshot"], duration=comment_audio.duration)

    # Merging...
    audios = concatenate_audioclips([title_audio, comment_audio])
    clips = concatenate_videoclips([title_clip, comment_clip], method="compose")

    # Exporting...
    final_clip = clips.set_audio(audios)
    final_clip.write_videofile(get_new_path(f"../../output{'/'+export_folder if export_folder else ''}", wrap(post["title"], 20)[0], "mp4"), fps=2)


    # Exporting the audio and clip separetly
    # audios.write_audiofile(get_new_path(f"../../output{'/'+export_folder if export_folder else ''}/audio", wrap(post["title"], 20)[0], "mp3"))
    # clips.write_videofile(get_new_path(f"../../output{'/'+export_folder if export_folder else ''}", wrap(post["title"], 20)[0], "mp4"), fps=2)
