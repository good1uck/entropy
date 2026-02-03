from playwright.async_api import Page
from bs4 import BeautifulSoup
import re

async def get_interactive_elements(page: Page) -> str:
    """
    Extracts a simplified representation of the DOM focused on interactive elements.
    This saves tokens compared to sending the raw HTML.
    """
    html = await page.content()
    soup = BeautifulSoup(html, "html.parser")
    
    # Remove scripts, styles, and SVGs to save tokens
    for element in soup(["script", "style", "svg", "meta", "link"]):
        element.decompose()

    # Find interactive elements
    interactive_tags = ["a", "button", "input", "select", "textarea"]
    elements = []
    
    for tag in interactive_tags:
        for node in soup.find_all(tag):
            # clean text
            text = node.get_text(strip=True)
            # get attributes
            attrs = node.attrs
            
            # Construct a simple description
            elem_desc = f"<{node.name}"
            if "id" in attrs:
                elem_desc += f" id='{attrs['id']}'"
            if "name" in attrs:
                elem_desc += f" name='{attrs['name']}'"
            if "class" in attrs:
                # simplify classes (optional, taking first 2 for context)
                classes = attrs.get("class", [])
                if classes:
                    elem_desc += f" class='{' '.join(classes[:2])}...'"
            
            elem_desc += f">{text}</{node.name}>"
            elements.append(elem_desc)

    return "\n".join(elements)

async def take_screenshot(page: Page, path: str):
    await page.screenshot(path=path)