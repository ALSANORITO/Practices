import importlib.util
import os
import sys

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
APP_DIR = os.path.join(BASE_DIR, "GA2-240201528-AA4-EV01")

if APP_DIR not in sys.path:
    sys.path.insert(0, APP_DIR)

spec = importlib.util.spec_from_file_location("ga2_app", os.path.join(APP_DIR, "app.py"))
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)

app = module.app

if __name__ == "__main__":
    port = int(os.environ.get("PORT", "5050"))
    app.run(host="0.0.0.0", port=port, debug=False)
