"""All-in-one web interface for diamond weight and inventory calculations."""
import argparse
import json
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import parse_qs

from carats import (
    carats_from_grams,
    carats_from_milligrams,
    carats_from_points,
    grams,
    grains,
    milligrams,
    pennyweights,
    points,
    troy_ounces,
)
from inventory import (
    average_weight,
    crown_angle,
    depth_percent,
    estimated_value,
    length_width_ratio,
    pavilion_angle,
    pieces_for_weight,
    price_per_carat,
    table_percent,
    total_weight,
    weight_range,
)


PAGE = r"""<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Diamond Carat Tools</title>
  <style>
    :root { color-scheme: light; --ink:#182335; --muted:#667085; --brand:#7957d5; --line:#dde3ed; --bg:#f4f7fb; }
    * { box-sizing:border-box; }
    body { margin:0; font-family:system-ui,-apple-system,"Segoe UI",sans-serif; color:var(--ink); background:var(--bg); }
    header { padding:28px 20px 18px; text-align:center; background:white; border-bottom:1px solid var(--line); }
    h1 { margin:0 0 6px; font-size:clamp(1.5rem,4vw,2.25rem); }
    header p { margin:0; color:var(--muted); }
    main { width:min(1100px,calc(100% - 32px)); margin:24px auto 48px; }
    .grid { display:grid; grid-template-columns:repeat(auto-fit,minmax(280px,1fr)); gap:16px; }
    .card { background:white; border:1px solid var(--line); border-radius:14px; padding:18px; box-shadow:0 4px 16px rgba(24,35,53,.05); }
    .card h2 { margin:0 0 14px; font-size:1.05rem; }
    label { display:block; margin:10px 0 5px; font-weight:650; font-size:.9rem; }
    input { width:100%; min-height:42px; border:1px solid #cfd7e5; border-radius:8px; padding:9px 10px; font:inherit; }
    input:focus { outline:3px solid rgba(121,87,213,.18); border-color:var(--brand); }
    button { margin-top:14px; min-height:42px; border:0; border-radius:8px; padding:9px 14px; background:var(--brand); color:white; font-weight:700; cursor:pointer; }
    button:hover { background:#6745c2; }
    output { display:block; min-height:24px; margin-top:12px; padding:10px; border-radius:8px; background:#f7f4ff; font-weight:750; overflow-wrap:anywhere; }
    output.error { background:#fff0f0; color:#a01e1e; }
    @media (prefers-reduced-motion:no-preference) { button { transition:.15s ease; } }
  </style>
</head>
<body>
  <header><h1>Diamond Carat Tools</h1><p>Weight conversion, measurements, valuation, and inventory calculations</p></header>
  <main><div class="grid" id="tools"></div></main>
  <script>
    const tools = [
      {title:"Convert carats", fields:[["carats","Carats","1"]]},
      {title:"Convert from milligrams", fields:[["milligrams","Milligrams","200"]]},
      {title:"Convert from grams", fields:[["grams","Grams","0.2"]]},
      {title:"Convert from diamond points", fields:[["points","Points","100"]]},
      {title:"Stone total weight", fields:[["weights","Weights (comma or space separated)","1.25, 0.35"]]},
      {title:"Average and weight range", fields:[["weights","Weights (comma or space separated)","1.25, 0.75, 1.00"]]},
      {title:"Price per carat", fields:[["price","Total price","900"],["carats","Weight (ct)","1.50"]]},
      {title:"Estimated value", fields:[["weight","Weight (ct)","1.50"],["price_per_carat","Price per carat","600"]]},
      {title:"Length-to-width ratio", fields:[["length","Length","9"],["width","Width","6"]]},
      {title:"Depth percentage", fields:[["depth","Depth","4"],["width","Width","6"]]},
      {title:"Table percentage", fields:[["table_width","Table width","3.6"],["diameter","Diameter","6"]]},
      {title:"Crown angle", fields:[["crown_height","Crown height","1"],["half_diameter","Half diameter","1"]]},
      {title:"Pavilion angle", fields:[["pavilion_depth","Pavilion depth","1"],["half_diameter","Half diameter","1"]]},
      {title:"Pieces for total weight", fields:[["total_weight","Total weight (ct)","5"],["target_weight","Target weight (ct)","0.25"]]}
    ];
    function splitWeights(value) { return value.split(/[,\s]+/).map(v => v.trim()).filter(Boolean); }
    async function calculate(operation, form) {
      const body = new FormData(form);
      body.set("operation",operation);
      const response = await fetch("/api/calculate", {method:"POST", body});
      const result = await response.json();
      const output = form.querySelector("output");
      output.classList.toggle("error", !response.ok);
      output.textContent = response.ok ? result.result : result.error;
    }
    const operations = ["carats","milligrams","grams","points","total-weight","summary","price-per-carat","estimated-value","ratio","depth-percent","table-percent","crown-angle","pavilion-angle","pieces-for-weight"];
    document.getElementById("tools").innerHTML = tools.map((tool,i)=>`
      <section class="card"><h2>${tool.title}</h2><form>
      ${tool.fields.map(([name,label,value])=>`<label>${label}<input name="${name}" value="${value}" type="text" inputmode="decimal" required></label>`).join("")}
      <button type="submit">Calculate</button><output role="status" aria-live="polite"></output>
      </form></section>`).join("");
    document.querySelectorAll(".card form").forEach((form,i)=>{
      form.addEventListener("submit", event=>{
        event.preventDefault();
        if (form.elements.weights) {
          form.elements.weights.value = splitWeights(form.elements.weights.value).join(",");
        }
        calculate(operations[i],form);
      });
    });
  </script>
</body>
</html>"""


def format_decimal(value):
    if isinstance(value, (tuple, list)):
        return " - ".join(format_decimal(item) for item in value)
    if not hasattr(value, "__format__") or isinstance(value, str):
        text = str(value)
    else:
        text = format(value, "f")
    if "." in text:
        text = text.rstrip("0").rstrip(".")
    return text


def split_weights(value):
    return [item for item in value.replace(",", " ").split() if item]


def calculate(operation, fields):
    if operation == "carats":
        value = fields["carats"]
        values = {
            "mg": format_decimal(milligrams(value)),
            "g": format_decimal(grams(value)),
            "pt": format_decimal(points(value)),
            "gr": format_decimal(grains(value)),
            "dwt": format_decimal(pennyweights(value)),
            "troy oz": format_decimal(troy_ounces(value)),
        }
        return "; ".join(f"{unit}: {number}" for unit, number in values.items())
    if operation == "milligrams":
        return f"{format_decimal(carats_from_milligrams(fields['milligrams']))} ct"
    if operation == "grams":
        return f"{format_decimal(carats_from_grams(fields['grams']))} ct"
    if operation == "points":
        return f"{format_decimal(carats_from_points(fields['points']))} ct"
    if operation == "total-weight":
        return f"{format_decimal(total_weight(split_weights(fields['weights'])))} ct"
    if operation == "summary":
        weights = split_weights(fields["weights"])
        average = format_decimal(average_weight(weights))
        minimum, maximum = weight_range(weights)
        return f"Average: {average} ct; Range: {format_decimal(minimum)} - {format_decimal(maximum)} ct"
    if operation == "price-per-carat":
        return f"{format(price_per_carat(fields['price'], fields['carats']), '.2f')} per ct"
    if operation == "estimated-value":
        return f"{format(estimated_value(fields['weight'], fields['price_per_carat']), '.2f')}"
    if operation == "ratio":
        return f"{format(length_width_ratio(fields['length'], fields['width']), '.3f')}"
    if operation == "depth-percent":
        return f"{format(depth_percent(fields['depth'], fields['width']), '.2f')}%"
    if operation == "table-percent":
        return f"{format(table_percent(fields['table_width'], fields['diameter']), '.2f')}%"
    if operation == "crown-angle":
        return f"{format(crown_angle(fields['crown_height'], fields['half_diameter']), '.2f')} degrees"
    if operation == "pavilion-angle":
        return f"{format(pavilion_angle(fields['pavilion_depth'], fields['half_diameter']), '.2f')} degrees"
    if operation == "pieces-for-weight":
        return f"{pieces_for_weight(fields['total_weight'], fields['target_weight'])} pieces"
    raise ValueError("unknown operation")


class DiamondHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path == "/" or self.path.startswith("/?"):
            index_path = Path(__file__).with_name("index.html")
            try:
                self.send_html(index_path.read_text(encoding="utf-8"))
            except FileNotFoundError:
                self.send_error(404, "index.html not found")
        else:
            self.send_error(404, "Not found")

    def do_POST(self):
        if self.path != "/api/calculate":
            self.send_error(404, "Not found")
            return
        try:
            length = int(self.headers.get("Content-Length", "0"))
            raw_body = self.rfile.read(length).decode("utf-8")
            content_type = self.headers.get("Content-Type", "")
            if "application/json" in content_type:
                fields = json.loads(raw_body)
            else:
                fields = {key: values[0] for key, values in parse_qs(raw_body).items()}
            operation = fields.pop("operation", "")
            result = calculate(operation, fields)
            self.send_json(200, {"result": result})
        except (json.JSONDecodeError, KeyError, ValueError, InvalidOperation, ArithmeticError) as error:
            self.send_json(400, {"error": str(error)})

    def send_html(self, content):
        data = content.encode("utf-8")
        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(data)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(data)

    def send_json(self, status, payload):
        data = json.dumps(payload).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def log_message(self, message, *args):
        print("%s - %s" % (self.address_string(), message % args))


def run(host="127.0.0.1", port=8080):
    server = ThreadingHTTPServer((host, port), DiamondHandler)
    print(f"Diamond tools running at http://{host}:{port}")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        server.server_close()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--host", default="127.0.0.1", help="interface to bind")
    parser.add_argument("--port", type=int, default=8080, help="HTTP port")
    args = parser.parse_args()
    run(args.host, args.port)


if __name__ == "__main__":
    main()
