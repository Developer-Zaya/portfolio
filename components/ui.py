from fasthtml.common import *

def Card(*content, header=None, footer=None, **kwargs):
    items = []
    if header:
        items.append(Header(header))
    items.extend(content)
    if footer:
        items.append(Footer(footer))
    return Article(*items, **kwargs)
