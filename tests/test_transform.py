from pathlib import Path
import json
from xml_transformer.transform import apply_changes, compare_xml

def test_transform(tmp_path: Path):
    base = Path(__file__).parent.parent / "examples"
    input_file = base / "input.xml"
    expected_file = base / "expected.xml"
    changes = json.loads((base / "changes.json").read_text())

    output_file = tmp_path / "output.xml"
    apply_changes(input_file, output_file, changes)

    assert compare_xml(output_file, expected_file)
