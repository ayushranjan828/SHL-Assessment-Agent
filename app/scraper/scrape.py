"""
SHL Product Catalog Scraper

Scrapes only Individual Test Solutions and stores them
as data/catalog.json

Usage:
    python -m app.scraper.scrape
"""

import json
import time
import logging
from pathlib import Path

import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s %(levelname)s %(message)s"
)

BASE_URL = "https://www.shl.com"

CATALOG_URL = (
    "https://www.shl.com/solutions/products/product-catalog/"
)

OUTPUT_FILE = Path("data/catalog.json")

HEADERS = {
    "User-Agent":
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"
}


class SHLCatalogScraper:

    def __init__(self):

        self.session = requests.Session()

        self.session.headers.update(HEADERS)

        self.catalog = []

        self.visited = set()

    # --------------------------------------------------------

    def get_soup(self, url):

        logging.info(f"Fetching {url}")

        response = self.session.get(
            url,
            timeout=30
        )

        response.raise_for_status()

        return BeautifulSoup(
            response.text,
            "html.parser"
        )

    # --------------------------------------------------------

    def scrape(self):

        soup = self.get_soup(CATALOG_URL)

        product_links = self.extract_product_links(soup)

        logging.info(
            "Found %d product pages",
            len(product_links)
        )

        for link in product_links:

            try:

                assessment = self.scrape_product(link)

                if assessment:

                    self.catalog.append(assessment)

            except Exception as e:

                logging.exception(e)

            time.sleep(0.4)

        self.save()

    # --------------------------------------------------------

    def extract_product_links(self, soup):

        """
        Collect links to Individual Test Solutions.

        NOTE:
        You may need to update the CSS selectors
        after inspecting the live website.
        """

        links = []

        for a in soup.find_all("a", href=True):

            href = a["href"]

            if "/products/" not in href:
                continue

            url = urljoin(BASE_URL, href)

            if url in self.visited:
                continue

            self.visited.add(url)

            links.append(url)

        return sorted(links)

    # --------------------------------------------------------

    def scrape_product(self, url):

        soup = self.get_soup(url)

        title = self.get_title(soup)

        if not title:
            return None

        description = self.get_description(soup)

        metadata = self.extract_metadata(soup)

        return {

            "name": title,

            "url": url,

            "description": description,

            "test_type": metadata.get(
                "test_type",
                ""
            ),

            "assessment_length": metadata.get(
                "assessment_length",
                ""
            ),

            "job_levels": metadata.get(
                "job_levels",
                ""
            ),

            "languages": metadata.get(
                "languages",
                ""
            ),

            "skills": metadata.get(
                "skills",
                []
            ),

            "categories": metadata.get(
                "categories",
                []
            ),
        }

    # --------------------------------------------------------

    def get_title(self, soup):

        h1 = soup.find("h1")

        if h1:
            return h1.get_text(strip=True)

        return ""

    # --------------------------------------------------------

    def get_description(self, soup):

        meta = soup.find(
            "meta",
            attrs={"name": "description"}
        )

        if meta:

            return meta.get(
                "content",
                ""
            ).strip()

        paragraph = soup.find("p")

        if paragraph:

            return paragraph.get_text(
                " ",
                strip=True
            )

        return ""

    # --------------------------------------------------------

    def extract_metadata(self, soup):

        """
        Generic metadata parser.

        Update selectors according to the SHL page.
        """

        data = {

            "test_type": "",

            "assessment_length": "",

            "job_levels": "",

            "languages": "",

            "skills": [],

            "categories": []
        }

        tables = soup.find_all("table")

        for table in tables:

            rows = table.find_all("tr")

            for row in rows:

                cells = row.find_all(["td", "th"])

                if len(cells) != 2:
                    continue

                key = cells[0].get_text(
                    " ",
                    strip=True
                ).lower()

                value = cells[1].get_text(
                    " ",
                    strip=True
                )

                if "test type" in key:

                    data["test_type"] = value

                elif "duration" in key:

                    data["assessment_length"] = value

                elif "job level" in key:

                    data["job_levels"] = value

                elif "language" in key:

                    data["languages"] = value

        #
        # Skills
        #

        skill_section = soup.find_all(
            class_="skill"
        )

        for item in skill_section:

            text = item.get_text(
                strip=True
            )

            if text:
                data["skills"].append(text)

        #
        # Categories
        #

        category_section = soup.find_all(
            class_="category"
        )

        for item in category_section:

            text = item.get_text(
                strip=True
            )

            if text:
                data["categories"].append(text)

        return data

    # --------------------------------------------------------

    def save(self):

        OUTPUT_FILE.parent.mkdir(
            parents=True,
            exist_ok=True
        )

        with open(
            OUTPUT_FILE,
            "w",
            encoding="utf-8"
        ) as f:

            json.dump(
                self.catalog,
                f,
                indent=4,
                ensure_ascii=False
            )

        logging.info(
            "Saved %d assessments",
            len(self.catalog)
        )


def main():

    scraper = SHLCatalogScraper()

    scraper.scrape()


if __name__ == "__main__":

    main()