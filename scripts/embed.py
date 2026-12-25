"""Copy data/services.json into the embedded block of index.html."""
import os
base = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
html = open(os.path.join(base, "index.template.html")).read()
data = open(os.path.join(base, "data/services.json")).read().replace("</", "<\\/")
open(os.path.join(base, "index.html"), "w").write(html.replace("__DATA__", data))
print("index.html updated")
