"""Smoke test for the generated video_research_platform package.

Verifies the src-layout package imports and its placeholder behaves.
Extend alongside features (see docs/testing-strategy.md); tag tests
with TEST/REQ ids as the suite grows.
"""

from video_research_platform import greet


def test_greet_default():
    assert greet() == "Hello, world!"


def test_greet_named():
    assert greet("researcher") == "Hello, researcher!"
