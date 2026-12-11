from pathlib import Path
# Reproducible, generic wiring sketch (not a Fritzing render).
# Run: python docs/diagrams/src/draw_wiring.py
svg = r'''<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="480" viewBox="0 0 1000 480">
<rect width="1000" height="480" fill="#ffffff"/>
<text x="70" y="38" font-size="22" font-family="Arial" font-weight="bold">ESP32 wiring overview — generic schematic, not Fritzing</text>
<rect x="70" y="100" width="300" height="300" rx="18" fill="#263746" stroke="#111" stroke-width="3"/>
<text x="220" y="135" fill="white" font-size="24" text-anchor="middle" font-family="Arial">ESP32 DevKit</text>
<rect x="650" y="95" width="270" height="315" rx="12" fill="#f1f5f9" stroke="#334155" stroke-width="2"/>
<text x="785" y="130" font-size="22" text-anchor="middle" font-family="Arial">Sensors / module</text>
<text x="95" y="190" fill="white" font-size="18" font-family="Arial">3V3 / VCC</text><text x="95" y="245" fill="white" font-size="18" font-family="Arial">GND</text><text x="95" y="300" fill="white" font-size="18" font-family="Arial">Signal pins</text>
<text x="675" y="190" font-size="18" font-family="Arial">VCC / supply</text><text x="675" y="245" font-size="18" font-family="Arial">GND</text><text x="675" y="300" font-size="18" font-family="Arial">Sensor signals</text>
<path d="M370 185 H650" stroke="#dc2626" stroke-width="6" fill="none"/><path d="M370 240 H650" stroke="#111827" stroke-width="6" fill="none"/><path d="M370 295 H650" stroke="#2563eb" stroke-width="6" fill="none"/>
<text x="500" y="170" fill="#dc2626" font-size="15" text-anchor="middle" font-family="Arial">RED: VCC</text><text x="500" y="228" fill="#111827" font-size="15" text-anchor="middle" font-family="Arial">BLACK: GND</text><text x="500" y="282" fill="#2563eb" font-size="15" text-anchor="middle" font-family="Arial">SIGNAL</text>
<text x="70" y="445" font-size="15" font-family="Arial">Use the pin table in README; verify each module voltage and pinout before powering.</text>
</svg>'''
out = Path(__file__).resolve().parents[1] / "wiring.svg"
out.write_text(svg, encoding="utf-8")
print(out)
