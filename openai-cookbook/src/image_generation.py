"""
Image generation and editing with GPT Image.

Vendored from openai/openai-cookbook examples/Generate_Images_With_GPT_Image.ipynb.
Code cells extracted from notebook; markdown stripped.
"""

import base64
import os
from openai import OpenAI
from PIL import Image
from io import BytesIO

client = OpenAI()

folder_path = "imgs"
os.makedirs(folder_path, exist_ok=True)


def generate_basic_image():
    prompt1 = "Render a realistic image of a teardrop-shaped iridescent blob alien with glowing veins."
    img_path1 = "imgs/glorptak.jpg"

    result1 = client.images.generate(
        model="gpt-image-1",
        prompt=prompt1,
        size="1024x1024",
    )

    image_base64 = result1.data[0].b64_json
    image_bytes = base64.b64decode(image_base64)
    image = Image.open(BytesIO(image_bytes))
    image = image.resize((300, 300), Image.LANCZOS)
    image.save(img_path1, format="JPEG", quality=80, optimize=True)
    return img_path1


def generate_custom_image():
    prompt2 = "generate a portrait, pixel-art style, of a grey tabby cat dressed as a blond woman on a dark background."
    img_path2 = "imgs/cat_portrait_pixel.jpg"

    result2 = client.images.generate(
        model="gpt-image-1",
        prompt=prompt2,
        quality="low",
        output_compression=50,
        output_format="jpeg",
        size="1024x1536",
    )

    image_base64 = result2.data[0].b64_json
    image_bytes = base64.b64decode(image_base64)
    image = Image.open(BytesIO(image_bytes))
    image = image.resize((250, 375), Image.LANCZOS)
    image.save(img_path2, format="JPEG", quality=80, optimize=True)
    return img_path2


def generate_transparent_image():
    prompt3 = "generate a pixel-art style picture of a green bucket hat with a pink quill on a transparent background."
    img_path3 = "imgs/hat.png"

    result3 = client.images.generate(
        model="gpt-image-1",
        prompt=prompt3,
        quality="low",
        output_format="png",
        size="1024x1024",
    )
    image_base64 = result3.data[0].b64_json
    image_bytes = base64.b64decode(image_base64)
    image = Image.open(BytesIO(image_bytes))
    image = image.resize((250, 250), Image.LANCZOS)
    image.save(img_path3, format="PNG")
    return img_path3


def edit_image(img_path2: str, img_path3: str):
    prompt_edit = "Combine the cat and the hat to show the cat wearing the hat in a tree, pixel-art style."
    img_path_edit = "imgs/cat_with_hat.jpg"

    img1 = open(img_path2, "rb")
    img2 = open(img_path3, "rb")

    result_edit = client.images.edit(
        model="gpt-image-1",
        image=[img1, img2],
        prompt=prompt_edit,
        size="1024x1536",
    )

    image_base64 = result_edit.data[0].b64_json
    image_bytes = base64.b64decode(image_base64)
    image = Image.open(BytesIO(image_bytes))
    image = image.resize((250, 375), Image.LANCZOS)
    image.save(img_path_edit, format="JPEG", quality=80, optimize=True)
    return img_path_edit


def edit_with_mask(img_path1: str, img_path_mask_alpha: str):
    prompt_mask_edit = "A strange character on a colorful galaxy background, with lots of stars and planets."
    mask = open(img_path_mask_alpha, "rb")
    img_input = open(img_path1, "rb")

    result_mask_edit = client.images.edit(
        model="gpt-image-1",
        prompt=prompt_mask_edit,
        image=img_input,
        mask=mask,
        size="1024x1024",
    )

    img_path_mask_edit = "imgs/mask_edit.png"
    image_base64 = result_mask_edit.data[0].b64_json
    image_bytes = base64.b64decode(image_base64)
    image = Image.open(BytesIO(image_bytes))
    image = image.resize((300, 300), Image.LANCZOS)
    image.save(img_path_mask_edit, format="JPEG", quality=80, optimize=True)
    return img_path_mask_edit


if __name__ == "__main__":
    p1 = generate_basic_image()
    p2 = generate_custom_image()
    p3 = generate_transparent_image()
    print(edit_image(p2, p3))
