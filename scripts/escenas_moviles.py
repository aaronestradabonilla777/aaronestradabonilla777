"""Build the self-contained close-ups used by the README's mobile picture sources."""

from pathlib import Path
from xml.etree import ElementTree as ET


ASSETS = Path(__file__).resolve().parents[1] / "assets"
ET.register_namespace("", "http://www.w3.org/2000/svg")


def build_mobile(name, view_box):
    parser = ET.XMLParser(target=ET.TreeBuilder(insert_comments=True))
    scene = ET.parse(ASSETS / f"{name}.svg", parser=parser)
    root = scene.getroot()
    _, _, width, height = view_box.split()
    root.attrib.update(viewBox=view_box, width=width, height=height)
    if name == "night-city":
        root.find(".//*[@id='identity']").set("transform", "translate(435 12) scale(.63)")
        root.find(".//*[@id='wordmark']").set("transform", "translate(54 100) scale(.47) skewX(-12)")
        root.find(".//*[@id='tower-district']").attrib.update(x="435", width=width, viewBox="219 0 525 324")
        root.find(".//*[@id='night-market']").attrib.update(x="435", width=width, height="274", viewBox="54 0 525 274")
        root.find(".//*[@id='stack-icons']").set("transform", "translate(45 222) scale(1.12)")
        root.find(".//*[@id='title-shade']").attrib.update(x="435", width="322", opacity=".64")
    if name == "atlantis":
        root.find(".//*[@id='caption']").set("transform", "translate(474 18) scale(.58)")
        root.find(".//*[@id='shade']").attrib.update(x2="0", y2="1")
        root.find(".//*[@id='caption-shade']").attrib.update(x="455", y="0", width="482", height="145", opacity=".76")
    if name == "arcadia":
        root.find(".//*[@id='teaser-link']").set("transform", "translate(468 386)")
        root.find(".//*[@id='caption']").set("transform", "translate(466 22) scale(.52)")
        root.find(".//*[@id='caption-shadow']").attrib.update(x="450", width="245")
        visor = root.find(".//*[@id='visor']")
        visor.set("transform", "translate(450 0) scale(.5104167 1)")
    root.insert(0, ET.Comment(f" Generated from {name}.svg by scripts/escenas_moviles.py "))
    content = ET.tostring(root, encoding="unicode")
    (ASSETS / f"{name}-movil.svg").write_text(content + "\n", encoding="utf-8")


if __name__ == "__main__":
    build_mobile("night-city", "435 0 525 996")
    build_mobile("atlantis", "455 0 482 334")
    build_mobile("arcadia", "450 0 490 452")
