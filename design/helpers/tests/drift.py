"""Test-local formatter reuse for write and check cycles."""
from functools import cache
from unittest.mock import patch


def reuse_formatting(renderer):
    """Share only identical ordered batches and settings within this patch."""
    format_pages = renderer.format_pages

    @cache
    def formatted(items, **settings):
        return format_pages(dict(items), **settings)

    def format_batch(pages, **settings):
        return formatted(tuple(pages.items()), **settings).copy()

    return patch.object(renderer, "format_pages", format_batch)
