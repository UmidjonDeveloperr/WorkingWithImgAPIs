import base64
import mimetypes
import os
from google import genai
from google.genai import types
from dotenv import load_dotenv
import time
from pathlib import Path

load_dotenv()

index = 0


def save_binary_file(file_name, data):
    f = open(file_name, "wb")
    f.write(data)
    f.close()
    print(f"File saved to to: {file_name}")


def generate(image_paths: list[str], prompt: str):
    start_time = time.time()

    client = genai.Client(
        api_key=os.environ.get("GEMINI_API_KEY"),
    )

    # with open("/home/umidjon/cv_projects/working_img_api/app/images/people_timage.png", "rb") as f:
    #     image_bytes = f.read()

    model = "gemini-2.5-flash-image"

    contents = _load_image_parts(image_paths)
    contents.append(genai.types.Part.from_text(text=prompt))

    img_file_name = Path(image_paths[0]).stem

    # contents = [
    #     types.Content(
    #         role="user",
    #         parts=[
    #             types.Part.from_bytes(data=image_bytes, mime_type="image/jpeg"),

    #             types.Part.from_text(text="""Edit an image, people are holding coffee cups, looking at each other, and some of them are drinking their coffee."""),
    #         ],
    #     ),
    # ]
    generate_content_config = types.GenerateContentConfig(
        response_modalities=[
            "IMAGE",
            "TEXT",
        ],
    )

    file_index = 0
    for chunk in client.models.generate_content_stream(
        model=model,
        contents=contents,
        config=generate_content_config,
    ):
        if (
            chunk.candidates is None
            or chunk.candidates[0].content is None
            or chunk.candidates[0].content.parts is None
        ):
            continue
        if chunk.candidates[0].content.parts[0].inline_data and chunk.candidates[0].content.parts[0].inline_data.data:
            global index
            file_name = f"{img_file_name}_{index}"
            index += 1
            file_index += 1
            inline_data = chunk.candidates[0].content.parts[0].inline_data
            data_buffer = inline_data.data
            file_extension = mimetypes.guess_extension(inline_data.mime_type)
            save_binary_file(f"{file_name}{file_extension}", data_buffer)
            total_time = time.time() - start_time
            print(f"Total time: {total_time}")
        else:
            print(chunk.text)

def _load_image_parts(image_paths: list[str]) -> list[types.Part]:
    """Loads image files and converts them into GenAI Part objects."""
    parts = []
    for image_path in image_paths:
        with open(image_path, "rb") as f:
            image_data = f.read()
        mime_type = _get_mime_type(image_path)
        parts.append(
            types.Part(inline_data=types.Blob(data=image_data, mime_type=mime_type))
        )
    return parts

def _get_mime_type(file_path: str) -> str:
    """Guesses the MIME type of a file based on its extension."""
    mime_type, _ = mimetypes.guess_type(file_path)
    if mime_type is None:
        raise ValueError(f"Could not determine MIME type for {file_path}")
    return mime_type

if __name__ == "__main__":

    images_folder = Path("/home/umidjon/Downloads/Telegram Desktop/passport_5k")

    all_image_paths = [f"/home/umidjon/Downloads/Telegram Desktop/passport_5k/{p.name}" for p in images_folder.iterdir() if p.suffix.lower() in {".jpg", ".png", ".jpeg", ".bmp", ".webp"}]

    # all_image_paths = ["/home/umidjon/Downloads/Telegram Desktop/image_2025-11-24_11-25-13.png"]

    all_image_paths = all_image_paths[:240]

    all_image_paths = sorted(all_image_paths)

    num_images = len(all_image_paths)

    final_prompt = """Generate a highly realistic version of this person. Keep the head and body posture natural, but make the person appear **far away from the camera**, as if the camera zoomed out a little, so the person is smaller in the frame.  

                    The person should also **slightly shift their gaze and face orientation toward another side**, with only a small, natural angle change (no full head turn).  

                    Preserve all facial features, expression, hairstyle, skin texture, lighting, and clothing exactly as in the original. Identity and realism must be fully maintained.  

                    Change the background subtly to a new, natural environment that complements the original scene. The background should differ slightly in color, elements, or texture, without affecting lighting or realism.  

                    The overall image should look like a genuine photograph. The person remains the focal point, but appears **visibly farther away**, with all changes natural and minimal.
                    """

    if final_prompt is None or final_prompt == "":
        if num_images == 1:
            final_prompt = "Turn this image into a professional quality studio shoot with better lighting and depth of field."
        else:
            final_prompt = "Combine the subjects of these images in a natural way, producing a new image."
    # generate([all_image_paths],  final_prompt) 


    for i in range(len(all_image_paths)):
        generate([all_image_paths[i]], final_prompt)
        generate([all_image_paths[i]], final_prompt)
