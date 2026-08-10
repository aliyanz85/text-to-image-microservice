"""
Unit Test Suite
Author: Aliyan Zafar
Description: Tests for the image generation inference layer.
"""

import os
from app.model import generate_image_from_prompt


def test_generate_image():
    path = generate_image_from_prompt("test")
    assert path.endswith("test.png")
    assert os.path.exists(path)
