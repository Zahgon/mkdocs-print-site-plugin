import logging
import re
from typing import List, Tuple

import jinja2
from mkdocs.structure.toc import AnchorLink, TableOfContents

from mkdocs_print_site_plugin.exclude import exclude
from mkdocs_print_site_plugin.urls import (
    fix_internal_links,
    get_page_key,
)
from mkdocs_print_site_plugin.utils import get_section_id

logger = logging.getLogger("mkdocs.plugins")


class Renderer(object):
    """
    Renders the print site page.
    """

    def __init__(
        self,
        plugin_config,
        mkdocs_config=None,
        cover_page_template_path="",
        banner_template_path="",
        print_page=None,
    ):
        """
        Inits the class.
        """
        self.plugin_config = plugin_config
        self.mkdocs_config = mkdocs_config or {}
        self.cover_page_template_path = cover_page_template_path
        self.banner_template_path = banner_template_path
        self.print_page = print_page

        self.items = []

    def _get_items(self):
        pass

    def write_combined(self) -> Tuple[str, TableOfContents]:
        """
        Generates the HTML of the page that combines all page into one, while filling
        a table of contents.
        """
        pass

    def _cover_page(self):
        """
        Inserts the cover page.
        """
        pass

    def _print_site_banner(self):
        """
        Inserts the print site banner.
        """
        pass

    def _toc(self):
        """
        Inserts the table of contents.
        """
        pass

    def _set_inner_heading_styles(self, id: str, prefix: str, level: int) -> str:
        """
        By "inner heading" we mean that even if the heading numbers are fully determined by
        the nav's hierarchy, if a page has number 3.2.1, we will add a further numbering
        to headings such as h2 and h3 inside the page, so that the first h2 that appears is
        3.2.1.1, the next one is 3.2.1.2, etc. In this case we will require that the number
        of items in this index be <= toc_depth, which is not the case in the ToC (as its depth
        is fully determined by the nav's depth).
        """
        pass
