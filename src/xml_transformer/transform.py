import xml.etree.ElementTree as ET
from pathlib import Path
import json

def apply_changes(input_xml: Path, output_xml: Path, changes_map: dict) -> None:
    tree = ET.parse(input_xml)
    root = tree.getroot()
    for xpath, val in changes_map.items():
        elem = root.find(xpath)
        if elem is None:
            raise ValueError(f"XPath {xpath} not found")
        elem.text = val
    tree.write(output_xml, encoding="utf-8", xml_declaration=True)

def compare_xml(file1: Path, file2: Path) -> bool:
    t1 = ET.parse(file1).getroot()
    t2 = ET.parse(file2).getroot()
    return ET.tostring(t1) == ET.tostring(t2)
