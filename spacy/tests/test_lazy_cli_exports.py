import subprocess
import sys


def test_cli_is_loaded_on_public_first_use():
    program = """
import sys
import spacy

assert "spacy.cli.info" not in sys.modules
assert {"cli", "displacy", "info", "training"} <= set(dir(spacy))
assert "spacy.cli.info" not in sys.modules
assert list(spacy.blank("en")("Hello. Next!"))[0].text == "Hello"
assert "spacy.cli.info" not in sys.modules

from spacy import info
from spacy.cli.info import info as implementation

assert spacy.info is info is implementation
assert info(silent=True)["spacy_version"] == spacy.__version__
namespace = {}
exec("from spacy import *", namespace)
assert namespace["info"] is implementation
for name in ("cli", "displacy", "training"):
    assert namespace[name] is sys.modules[f"spacy.{name}"]
"""
    subprocess.run([sys.executable, "-I", "-B", "-c", program], check=True, timeout=60)
