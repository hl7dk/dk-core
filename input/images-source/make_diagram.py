"""Generate the terminology overview SVG in two variants (full, and IG without the internal notes).

Source of input/images/terminology-overview.svg, the diagram on the Terminology page. Edit the numbers and
labels here and regenerate, instead of editing the SVG by hand:

    python3 input/images-source/make_diagram.py /tmp/terminology-overview-full.svg input/images/terminology-overview.svg

The first file is the full variant (with the internal gap and server notes), the second is the one the IG uses.
The same diagram is kept in hl7dk/dk-sks-terminology-automation (docs/), which generates the resources shown in it.
"""
import sys
from xml.sax.saxutils import escape as esc

W = 1770
SRC_X, SRC_W = 24, 190
GEN_X, GEN_W = 250, 220
RES_X, RES_W = 510, 440
HOST_X, HOST_W = 1010, 300
BASE_X, BASE_W = 1430, 316
ROW0, PITCH, BOXH = 120, 100, 80


def row_y(i):
    return ROW0 + i * PITCH


def t(x, y, text, cls=None):
    c = f' class="{cls}"' if cls else ""
    return f'  <text x="{x}" y="{y}"{c}>{esc(text)}</text>'


def arrow(x1, x2, y, cls="arrow"):
    return f'  <path class="{cls}" d="M{x1} {y} H{x2 - 4}"/>'


def build(full: bool) -> str:
    o = []
    height = 1192 if full else 1172
    o.append(f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {height}" width="{W}" height="{height}" role="img" aria-labelledby="t d" font-family="-apple-system, 'Segoe UI', Helvetica, Arial, sans-serif">
  <title id="t">{"dk-sks-terminology-automation" if full else "Danish terminology"}: what is generated and where it is hosted</title>
  <desc id="d">Sources feed three generator scripts. They produce six resources. Two Danish supplements for ICD-10 and ICPC-2 go to FHIR/packages and are served by tx.fhir.org, where the international ICD-10 and ICPC-2 already exist. Four resources (SKS, SKS diagnoses, ICD-10 Danish extensions and a Danish ICPC-2 to ICD-10 ConceptMap) go to the Nordic terminology server. The international WONCA ICPC-2 to ICD-10 ConceptMap already exists as well. The NPU laboratory terminology is also hosted on the Nordic terminology server, but is not generated here.</desc>
  <style>
    text {{ fill: #1f2933; font-size: 13px; }}
    .h {{ font-size: 20px; font-weight: 700; }}
    .sub {{ fill: #5b6770; font-size: 13px; }}
    .col {{ fill: #5b6770; font-size: 12px; font-weight: 700; letter-spacing: .08em; }}
    .b {{ font-weight: 700; }}
    .m {{ font-family: ui-monospace, 'SF Mono', Menlo, Consolas, monospace; font-size: 11px; fill: #5b6770; }}
    .s {{ font-size: 12px; fill: #5b6770; }}
    .lab {{ font-size: 11px; fill: #3d4852; font-weight: 600; }}
    .box {{ fill: #f6f8fa; stroke: #c3ccd4; stroke-width: 1.2; }}
    .src {{ fill: #e9ecef; stroke: #c3ccd4; stroke-width: 1.2; }}
    .rp {{ fill: #f6f8fa; stroke: #1a6fd4; stroke-width: 1.6; }}
    .rn {{ fill: #f6f8fa; stroke: #1a8a5a; stroke-width: 1.6; }}
    .hp {{ fill: #e8f1fc; stroke: #1a6fd4; stroke-width: 1.6; }}
    .hn {{ fill: #e6f5ee; stroke: #1a8a5a; stroke-width: 1.6; }}
    .base {{ fill: #f1f3f5; stroke: #7b8794; stroke-width: 1.4; stroke-dasharray: 6 4; }}
    .note {{ fill: #fff4e0; stroke: #b26a00; stroke-width: 1.2; stroke-dasharray: 5 4; }}
    .info {{ fill: #f6f8fa; stroke: #c3ccd4; stroke-width: 1.2; }}
    .arrow {{ stroke: #8795a1; stroke-width: 1.6; fill: none; stroke-dasharray: 6 5; marker-end: url(#a);
              animation: flow 0.9s linear infinite; }}
    .arrowd {{ stroke: #8795a1; stroke-width: 1.6; fill: none; stroke-dasharray: 5 4; marker-end: url(#a);
               animation: flowd 1.4s linear infinite; }}
    @keyframes flow {{ to {{ stroke-dashoffset: -11; }} }}
    @keyframes flowd {{ to {{ stroke-dashoffset: -9; }} }}
    @media (prefers-reduced-motion: reduce) {{ .arrow, .arrowd {{ animation: none; }} }}
    .tp {{ fill: #1a6fd4; font-weight: 700; }}
    .tn {{ fill: #1a8a5a; font-weight: 700; }}
    .tw {{ fill: #b26a00; font-weight: 700; }}
  </style>
  <defs>
    <marker id="a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
      <path d="M0 0 L10 5 L0 10 z" fill="#8795a1"/>
    </marker>
  </defs>

  <rect width="{W}" height="{height}" fill="#ffffff"/>
''')
    title = ("dk-sks-terminology-automation: what is generated, and where it is hosted" if full
             else "Danish terminology: what is generated, and where it is hosted")
    o.append(t(24, 38, title, "h"))
    o.append(t(24, 60, "Output files are committed under fhir/. DK Core refers to everything by canonical URL; "
                       "it does not carry these code systems itself.", "sub"))
    o.append(t(SRC_X, 96, "SOURCE", "col"))
    o.append(t(GEN_X, 96, "GENERATOR (scripts/)", "col"))
    o.append(t(RES_X, 96, "RESOURCE (fhir/)", "col"))
    o.append(t(HOST_X, 96, "HOSTED ON (published manually)", "col"))
    o.append(t(BASE_X, 96, "ALREADY EXISTS (international)", "col"))

    def src(y, h, title_, lines):
        o.append(f'  <rect class="src" x="{SRC_X}" y="{y}" width="{SRC_W}" height="{h}" rx="8"/>')
        o.append(t(SRC_X + 14, y + 26, title_, "b"))
        for i, ln in enumerate(lines):
            o.append(t(SRC_X + 14, y + 46 + i * 19, ln, "s"))

    def res(i, cls, name, line2, ident):
        y = row_y(i)
        o.append(f'  <rect class="{cls}" x="{RES_X}" y="{y}" width="{RES_W}" height="{BOXH}" rx="8"/>')
        o.append(t(RES_X + 14, y + 26, name, "b"))
        o.append(t(RES_X + 14, y + 45, line2, "s"))
        o.append(t(RES_X + 14, y + 64, ident, "m"))
        o.append(arrow(GEN_X + GEN_W, RES_X, y + 40))
        o.append(arrow(RES_X + RES_W, HOST_X, y + 40))

    # --- sources ---
    src(row_y(0), BOXH, "KiAP ICPC-2-DK", ["Access file (.accdb), v4.4", "Danish labels and guidance"])
    src(320, 160, "SKScomplete.txt", ["Sundhedsdatastyrelsen,", "SKS download", "+ ICD-10 from tx.fhir.org", "New release quarterly,", "live 1 Jan/Apr/Jul/Oct"])
    src(row_y(5), BOXH, "KiAP ICPC-2-DK", ["same Access file,", "forward conversion table"])
    o.append(arrow(SRC_X + SRC_W, GEN_X, row_y(0) + 40))
    o.append(arrow(SRC_X + SRC_W, GEN_X, 400))
    o.append(arrow(SRC_X + SRC_W, GEN_X, row_y(5) + 40))

    # --- NPU (hosted on the Nordic server, not generated here) ---
    ny = row_y(6)
    src(ny, BOXH, "NPU", ["Sundhedsdatastyrelsen", "lab. properties and units"])
    o.append(arrow(SRC_X + SRC_W, RES_X, ny + 40))
    o.append(t(GEN_X + 10, ny + 33, "not generated here", "s"))
    o.append(t(GEN_X + 10, ny + 57, "release cycle: not tracked here", "lab"))
    o.append(f'  <rect class="base" x="{RES_X}" y="{ny}" width="{RES_W}" height="{BOXH}" rx="8"/>')
    o.append(t(RES_X + 14, ny + 26, "NPU Terminology CodeSystem", "b"))
    o.append(t(RES_X + 14, ny + 45, "complete · 27,891 concepts · maintained outside this repo", "s"))
    o.append(t(RES_X + 14, ny + 64, "http://npu-terminology.org", "m"))
    o.append(arrow(RES_X + RES_W, HOST_X, ny + 40))

    # --- generators ---
    def gen(y, h, name, lines):
        o.append(f'  <rect class="box" x="{GEN_X}" y="{y}" width="{GEN_W}" height="{h}" rx="8"/>')
        o.append(t(GEN_X + 14, y + 26, name, "b"))
        for k, ln in enumerate(lines):
            o.append(t(GEN_X + 14, y + 45 + k * 19, ln, "s"))

    gen(row_y(0), BOXH, "icpc2_da_supplement.py", ["checks codes against the", "base ICPC-2 on tx.fhir.org"])
    gen(row_y(5), BOXH, "icpc2_icd10_conceptmap.py", ["compares with the base", "ICPC-2 mapping and reports"])
    for i in (0, 5):
        o.append(t(GEN_X + 14, row_y(i) + BOXH + 14, "checked weekly, PR on change", "lab"))
    gy = row_y(1)
    o.append(f'  <rect class="box" x="{GEN_X}" y="{gy}" width="{GEN_W}" height="380" rx="8"/>')
    o.append(t(GEN_X + 14, gy + 30, "sks_icd10_diff.py", "b"))
    o.append(t(GEN_X + 14, gy + 52, "splits SKS into:", "s"))
    blocks = (("• ICD-10 codes Denmark reuses", "→ Danish designations"),
              ("• non-diagnosis registers", "→ SKS fragment"),
              ("• D-hierarchy diagnoses", "→ legacy SKS diagnoses"),
              ("• Danish codes not in ICD-10", "→ ICD-10 Danish extensions"))
    for k, (a, b) in enumerate(blocks):
        yy = gy + 78 + k * 46
        o.append(t(GEN_X + 14, yy, a, "s"))
        o.append(t(GEN_X + 26, yy + 20, b, "s"))
    o.append(t(GEN_X + 14, gy + 278, "Also writes the mapping CSV", "s"))
    o.append(t(GEN_X + 14, gy + 296, "(git-ignored, not FHIR)", "s"))
    o.append(t(GEN_X + 14, gy + 330, "Scheduled quarterly, on the", "lab"))
    o.append(t(GEN_X + 14, gy + 346, "1st of Jan/Apr/Jul/Oct and", "lab"))
    o.append(t(GEN_X + 14, gy + 362, "the 18th of Mar/Jun/Sep/Dec", "lab"))

    # --- resources ---
    res(0, "rp", "CodeSystem-icpc2E-DK.json", "supplement · 686 concepts · da labels + guidance",
        "http://hl7.dk/fhir/core/CodeSystem/icpc2E-DK")
    res(1, "rp", "CodeSystem-icd10-da.json", "supplement · 10,563 concepts · da designations",
        "http://hl7.dk/fhir/core/CodeSystem/icd10-da")
    res(2, "rn", "CodeSystem-sks.json", "fragment · 38,157 concepts · own system",
        "OID 1.2.208.176.2.4 · system urn:oid:1.2.208.176.2.4")
    res(3, "rn", "CodeSystem-sks-diagnoses.json", "complete · 25,064 concepts · legacy D-hierarchy",
        "OID 1.2.208.176.2.4.12 · system urn:oid:1.2.208.176.2.4.12")
    res(4, "rn", "CodeSystem-icd10-danish-extensions.json", "complete · 14,501 concepts · not in plain ICD-10",
        "http://hl7.dk/fhir/core/CodeSystem/icd10-danish-extensions")
    res(5, "rn", "ConceptMap-icpc2-icd10.json", "Danish KiAP mapping · 2,476 pairs · not the WONCA map",
        "http://hl7.dk/fhir/core/ConceptMap/icpc2-icd10")

    # --- hosts (ours) ---
    o.append(f'  <rect class="hp" x="{HOST_X}" y="104" width="{HOST_W}" height="200" rx="10"/>')
    o.append(t(HOST_X + 16, 128, "FHIR/packages → fhir.tx.support", "tp"))
    o.append(t(HOST_X + 16, 146, "served by tx.fhir.org", "s"))
    o.append(t(HOST_X + 16, 172, "icpc2E-DK", "b"))
    o.append(t(HOST_X + 16, 190, "supplement: da labels, guidance", "s"))
    o.append(t(HOST_X + 16, 262, "icd10-da", "b"))
    o.append(t(HOST_X + 16, 280, "supplement: da designations", "s"))

    o.append(f'  <rect class="hn" x="{HOST_X}" y="316" width="{HOST_W}" height="500" rx="10"/>')
    o.append(t(HOST_X + 16, 334, "Nordic terminology server", "tn"))
    o.append(t(HOST_X + 16, 351, "tx-nordics.fhir.org", "s"))
    host_rows = ((2, "sks", "standalone; non-diagnosis codes only", None, "OID 1.2.208.176.2.4"),
                 (3, "sks-diagnoses", "standalone, legacy D-hierarchy", "DA022 = ICD-10 A02.2", "OID 1.2.208.176.2.4.12"),
                 (4, "icd10-danish-extensions", "own system, adds codes to ICD-10", "keeps sksCode and baseCategory", None),
                 (5, "icpc2-icd10 (ConceptMap)", "Danish KiAP mapping", "ICPC-2 → ICD-10 and extensions", None),
                 (6, "npu-terminology", "standalone; laboratory properties and units", "used by dk-core-NPUBasicObservation", None))
    for i, name, l1, l2, oid in host_rows:
        y0 = row_y(i) + (50 if i == 2 else 22)
        o.append(t(HOST_X + 16, y0, name, "b"))
        o.append(t(HOST_X + 16, y0 + 18, l1, "s"))
        nxt = y0 + 36
        if l2:
            o.append(t(HOST_X + 16, nxt, l2, "s"))
            nxt += 18
        if oid:
            o.append(t(HOST_X + 16, nxt, oid, "m"))

    # --- existing international resources (dashed) ---
    b0 = row_y(0)
    o.append(f'  <rect class="base" x="{BASE_X}" y="{b0}" width="{BASE_W}" height="{BOXH}" rx="8"/>')
    o.append(t(BASE_X + 14, b0 + 26, "ICPC-2 (WONCA), version 7.0", "b"))
    o.append(t(BASE_X + 14, b0 + 45, "complete, 744 codes · tx.fhir.org", "s"))
    o.append(t(BASE_X + 14, b0 + 64, "http://hl7.org/fhir/sid/icpc-2", "m"))
    b1 = row_y(1)
    o.append(f'  <rect class="base" x="{BASE_X}" y="{b1}" width="{BASE_W}" height="380" rx="8"/>')
    o.append(t(BASE_X + 14, b1 + 26, "ICD-10 (WHO), 2019-covid-expanded", "b"))
    o.append(t(BASE_X + 14, b1 + 45, "international edition · tx.fhir.org", "s"))
    o.append(t(BASE_X + 14, b1 + 64, "http://hl7.org/fhir/sid/icd-10", "m"))
    o.append(t(BASE_X + 14, b1 + 100, "icd10-da adds Danish texts to its codes.", "s"))
    o.append(t(BASE_X + 14, b1 + 218, "sks-diagnoses holds the same codes", "s"))
    o.append(t(BASE_X + 14, b1 + 236, "with a D prefix, e.g. DA022.", "s"))
    o.append(t(BASE_X + 14, b1 + 318, "The extensions add codes that", "s"))
    o.append(t(BASE_X + 14, b1 + 336, "ICD-10 does not have.", "s"))
    b5 = row_y(5)
    o.append(f'  <rect class="base" x="{BASE_X}" y="{b5}" width="{BASE_W}" height="{BOXH}" rx="8"/>')
    o.append(t(BASE_X + 14, b5 + 26, "ICPC-2 → ICD-10 (WONCA)", "b"))
    o.append(t(BASE_X + 14, b5 + 45, "ConceptMap · 9,912 pairs · fhir.tx.support", "s"))
    o.append(t(BASE_X + 14, b5 + 64, ".../ConceptMap/icpc-2-to-icd-10", "m"))

    def link(i, label, cls="arrowd"):
        y = row_y(i) + 40
        o.append(f'  <path class="{cls}" d="M{HOST_X + HOST_W} {y} H{BASE_X - 4}"/>')
        mid = (HOST_X + HOST_W + BASE_X) // 2
        o.append(f'  <text x="{mid}" y="{y - 7}" class="lab" text-anchor="middle">{esc(label)}</text>')

    link(0, "supplements")
    link(1, "supplements")
    link(3, "D-prefixed form")
    link(4, "extends")
    link(5, "differs from")

    # --- bottom notes ---
    if full:
        o.append(f'  <rect class="note" x="24" y="840" width="560" height="166" rx="8"/>')
        o.append(t(40, 866, "Gap: no SKS → ICD-10 ConceptMap", "tw"))
        o.append(t(40, 890, "SKS and ICD-10 are only linked through", "s"))
        o.append(t(40, 908, "• sks-icd10-mapping.csv in sks-icd10-out/ (git-ignored)", "s"))
        o.append(t(40, 926, "• the sksCode and baseCategory properties on the", "s"))
        o.append(t(52, 944, "ICD-10 Danish extensions", "s"))
        o.append(t(40, 968, "The ConceptMap that exists maps ICPC-2 → ICD-10 only.", "s"))
        o.append(f'  <rect class="info" x="600" y="840" width="560" height="166" rx="8"/>')
        o.append(t(616, 866, "Observed on the servers (Dec 2026)", "b"))
        o.append(t(616, 890, "• tx.fhir.org: ICPC-2 7.0 complete (744 codes), ICD-10 present", "s"))
        o.append(t(616, 908, "• Nordic: ICPC-2 is an empty stub (2.1.0, no concepts)", "s"))
        o.append(t(616, 926, "• Nordic also holds older copies of icd10-da and icpc2E-DK", "s"))
        o.append(t(628, 944, "(icpc2E-DK 3.7.0 has no concepts)", "s"))
        o.append(t(616, 968, "Supplements must sit on the same server as their base system.", "s"))
        o.append(t(616, 986, "• NPU: Nordic only (27,891 concepts), not on tx.fhir.org", "s"))
        o.append(f'  <rect class="info" x="1176" y="840" width="570" height="166" rx="8"/>')
        o.append(t(1192, 866, "How DK Core uses them (by canonical URL)", "b"))
        o.append(t(1192, 890, "• dk-core-diagnosis-codes: ICD-10 + extensions,", "s"))
        o.append(t(1204, 908, "declares the icd10-da supplement", "s"))
        o.append(t(1192, 926, "• dk-core-icpc2-codes: ICPC-2, declares icpc2E-DK", "s"))
        o.append(t(1192, 944, "• Condition slice SKS-D: legacy codes in urn:oid:…2.4.12", "s"))
        o.append(t(1192, 968, "• Danish displays only validate if the supplement is applied", "s"))
        o.append(t(1192, 986, "• dk-core-NPUBasicObservation: NPU codes, on the Nordic server", "s"))
        uy = 1022
        ly = 1164
    else:
        o.append(f'  <rect class="info" x="24" y="840" width="{W - 48}" height="136" rx="8"/>')
        o.append(t(40, 866, "How DK Core uses them (by canonical URL)", "b"))
        o.append(t(40, 890, "• dk-core-diagnosis-codes: ICD-10 + the Danish extensions, declares the icd10-da supplement", "s"))
        o.append(t(40, 910, "• dk-core-icpc2-codes: ICPC-2, declares the icpc2E-DK supplement", "s"))
        o.append(t(40, 930, "• Condition slice SKS-D: legacy diagnosis codes in urn:oid:1.2.208.176.2.4.12", "s"))
        o.append(t(40, 950, "• dk-core-NPUBasicObservation: NPU laboratory codes, hosted on the Nordic server", "s"))
        uy = 992
        ly = 1144

    # update frequency
    o.append(f'  <rect class="info" x="24" y="{uy}" width="{W - 48}" height="126" rx="8"/>')
    o.append(t(40, uy + 26, "How often it is updated", "b"))
    o.append(t(40, uy + 50, "• SKS, SKS diagnoses, ICD-10 Danish designations and extensions: quarterly. "
                            "The authority announces about the 17th of the month before; the new version is live "
                            "on 1 Jan / Apr / Jul / Oct.", "s"))
    o.append(t(40, uy + 70, "• ICPC-2 Danish supplement and ICPC-2 to ICD-10 ConceptMap: whenever KiAP releases a new "
                            "Access file (v4.4 is from 29 June 2026). The release page is checked every week.", "s"))
    o.append(t(40, uy + 90, "• NPU: separate release cycle, maintained by Sundhedsdatastyrelsen. "
                            "The international ICD-10 (2019) and ICPC-2 (7.0) do not change with these.", "s"))
    o.append(t(40, uy + 110, "• A new version reaches the servers only after a reviewed pull request and a manual publish.", "s"))

    # legend
    o.append(f'  <rect x="24" y="{ly}" width="14" height="10" rx="2" fill="none" stroke="#1a6fd4" stroke-width="1.6"/>')
    o.append(t(44, ly + 9, "generated, goes to FHIR/packages", "s"))
    o.append(f'  <rect x="250" y="{ly}" width="14" height="10" rx="2" fill="none" stroke="#1a8a5a" stroke-width="1.6"/>')
    o.append(t(270, ly + 9, "generated, goes to the Nordic terminology server", "s"))
    o.append(f'  <rect x="560" y="{ly}" width="14" height="10" rx="2" fill="#f1f3f5" stroke="#7b8794" stroke-width="1.4" stroke-dasharray="4 3"/>')
    o.append(t(580, ly + 9, "already exists, not generated here", "s"))
    o.append("</svg>\n")
    return "\n".join(o)


if __name__ == "__main__":
    out_full, out_ig = sys.argv[1], sys.argv[2]
    open(out_full, "w", encoding="utf-8").write(build(True))
    open(out_ig, "w", encoding="utf-8").write(build(False))
