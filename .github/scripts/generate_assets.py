#!/usr/bin/env python3
"""Generate cohesive light/dark architectural SVGs for PradipLalpura's GitHub profile."""

from __future__ import annotations

from pathlib import Path

ASSETS_DIR = Path(__file__).resolve().parents[2] / "assets"

FONT_DISPLAY = "Georgia, 'Times New Roman', serif"
FONT_SANS = "-apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif"
FONT_MONO = "ui-monospace, 'SFMono-Regular', Consolas, 'Liberation Mono', monospace"

THEMES = {
    "light": {
        "bg": "#F5F3EE",
        "surface": "#ECE8DF",
        "surface_elev": "#FAF9F6",
        "ink": "#12161F",
        "ink_sec": "#384152",
        "ink_muted": "#626B7A",
        "hairline": "#D6D0C4",
        "hairline_strong": "#B3AA99",
        "accent": "#C84B31",
        "accent_soft": "#F2DFDA",
        "teal": "#0D6E6E",
        "teal_soft": "#DCEFED",
        "grid": "#E4DFD4",
    },
    "dark": {
        "bg": "#10141B",
        "surface": "#161C26",
        "surface_elev": "#1B222E",
        "ink": "#ECE8DF",
        "ink_sec": "#B6B2A8",
        "ink_muted": "#838C9B",
        "hairline": "#252E3D",
        "hairline_strong": "#3B4659",
        "accent": "#E56B50",
        "accent_soft": "#2C1D1A",
        "teal": "#4FD1C5",
        "teal_soft": "#122929",
        "grid": "#1A212E",
    },
}


def build_hero(t: dict[str, str], mode: str) -> str:
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="400" viewBox="0 0 1200 400" fill="none" role="img" aria-label="Pradip Lalpura — Founder and CTO of Antarik ({mode})">
  <title>Pradip Lalpura — Founder &amp; CTO, Antarik</title>
  <defs>
    <pattern id="draftGrid" width="44" height="44" patternUnits="userSpaceOnUse">
      <path d="M 44 0 L 0 0 0 44" stroke="{t['grid']}" stroke-width="0.85"/>
    </pattern>
    <linearGradient id="scanGlow" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="{t['accent']}" stop-opacity="0"/>
      <stop offset="50%" stop-color="{t['accent']}" stop-opacity="0.16"/>
      <stop offset="100%" stop-color="{t['accent']}" stop-opacity="0"/>
    </linearGradient>
    <clipPath id="heroClip"><rect x="1" y="1" width="1198" height="398" rx="6"/></clipPath>
    <path id="spinePath" d="M 952 346 L 952 72"/>
    <style>
      .disp {{ font-family: {FONT_DISPLAY}; }}
      .sans {{ font-family: {FONT_SANS}; }}
      .mono {{ font-family: {FONT_MONO}; }}
      .layer-4 {{ animation: float4 6.4s cubic-bezier(0.37, 0, 0.63, 1) infinite; }}
      .layer-3 {{ animation: float3 6.4s cubic-bezier(0.37, 0, 0.63, 1) 0.45s infinite; }}
      .layer-2 {{ animation: float2 6.4s cubic-bezier(0.37, 0, 0.63, 1) 0.9s infinite; }}
      .layer-1 {{ animation: float1 6.4s cubic-bezier(0.37, 0, 0.63, 1) 1.35s infinite; }}
      @keyframes float4 {{ 0%, 100% {{ transform: translateY(0px); }} 50% {{ transform: translateY(-4.5px); }} }}
      @keyframes float3 {{ 0%, 100% {{ transform: translateY(0px); }} 50% {{ transform: translateY(-3.5px); }} }}
      @keyframes float2 {{ 0%, 100% {{ transform: translateY(0px); }} 50% {{ transform: translateY(-2.5px); }} }}
      @keyframes float1 {{ 0%, 100% {{ transform: translateY(0px); }} 50% {{ transform: translateY(-1.5px); }} }}
    </style>
  </defs>

  <g clip-path="url(#heroClip)">
    <rect width="1200" height="400" fill="{t['bg']}"/>

    <!-- Right Architectural Drafting Field -->
    <rect x="692" y="0" width="508" height="400" fill="{t['surface']}"/>
    <rect x="692" y="0" width="508" height="400" fill="url(#draftGrid)"/>
    <line x1="692" y1="0" x2="692" y2="400" stroke="{t['hairline']}" stroke-width="1"/>

    <!-- Subtle Vertical Sweep inside Drafting Field -->
    <rect x="692" y="-90" width="508" height="90" fill="url(#scanGlow)">
      <animate attributeName="y" values="-90;420;-90" dur="9s" repeatCount="indefinite"/>
    </rect>

    <!-- Top Architectural Registration Strip -->
    <line x1="0" y1="44" x2="1200" y2="44" stroke="{t['hairline']}" stroke-width="1"/>
    <text x="52" y="27" class="mono" font-size="11" font-weight="600" letter-spacing="0.12em" fill="{t['ink_muted']}">PRADIP LALPURA  ·  AHMEDABAD, IN</text>
    <text x="662" y="27" text-anchor="end" class="mono" font-size="11" font-weight="600" letter-spacing="0.12em" fill="{t['teal']}">ANTARIK-CO  ·  JPN STUDIO</text>
    <text x="1164" y="27" text-anchor="end" class="mono" font-size="10.5" letter-spacing="0.1em" fill="{t['ink_muted']}">SYSTEM TOPOLOGY</text>

    <!-- Left Editorial Masthead -->
    <text x="52" y="132" class="disp" font-size="56" font-weight="700" letter-spacing="-0.02em" fill="{t['ink']}">Pradip Lalpura</text>

    <!-- Signal Vermilion Kinetic Rule -->
    <line x1="52" y1="154" x2="642" y2="154" stroke="{t['hairline']}" stroke-width="1"/>
    <line x1="52" y1="154" x2="216" y2="154" stroke="{t['accent']}" stroke-width="2.5">
      <animate attributeName="x2" values="120;270;120" dur="6.5s" calcMode="spline" keySplines="0.37 0 0.63 1;0.37 0 0.63 1" repeatCount="indefinite"/>
    </line>

    <text x="52" y="182" class="mono" font-size="12" font-weight="700" letter-spacing="0.1em" fill="{t['accent']}">STUDENT  ·  FOUNDER &amp; CTO OF ANTARIK</text>

    <text x="52" y="220" class="sans" font-size="16" fill="{t['ink_sec']}">Engineering autonomous multi-agent workflows, Cloudflare Edge</text>
    <text x="52" y="244" class="sans" font-size="16" fill="{t['ink_sec']}">revenue consoles, and zero-cloud on-device mobile systems.</text>

    <!-- Bottom Precision Ledger Strip -->
    <g transform="translate(52, 286)">
      <line x1="0" y1="0" x2="598" y2="0" stroke="{t['hairline_strong']}" stroke-width="1"/>
      <line x1="0" y1="78" x2="598" y2="78" stroke="{t['hairline']}" stroke-width="1"/>
      <line x1="198" y1="12" x2="198" y2="66" stroke="{t['hairline']}" stroke-width="1"/>
      <line x1="398" y1="12" x2="398" y2="66" stroke="{t['hairline']}" stroke-width="1"/>

      <!-- Gliding Vernier Marker -->
      <rect x="0" y="-1" width="76" height="2.5" fill="{t['accent']}">
        <animate attributeName="x" values="0;522;0" dur="10s" calcMode="spline" keySplines="0.45 0 0.55 1;0.45 0 0.55 1" repeatCount="indefinite"/>
      </rect>

      <text x="0" y="26" class="mono" font-size="10" font-weight="700" letter-spacing="0.12em" fill="{t['ink_muted']}">PRIMARY DOMAINS</text>
      <text x="0" y="52" class="sans" font-size="15.5" font-weight="700" fill="{t['ink']}">MCP · Agents · Edge</text>

      <text x="218" y="26" class="mono" font-size="10" font-weight="700" letter-spacing="0.12em" fill="{t['ink_muted']}">ORGANIZATION</text>
      <text x="218" y="52" class="sans" font-size="15.5" font-weight="700" fill="{t['teal']}">Antarik.co (13 Builds)</text>

      <text x="418" y="26" class="mono" font-size="10" font-weight="700" letter-spacing="0.12em" fill="{t['ink_muted']}">CORE LANGUAGES</text>
      <text x="418" y="52" class="sans" font-size="15.5" font-weight="700" fill="{t['ink']}">TS · Python · Dart · C</text>
    </g>

    <!-- Right Quadrant: Kinetic 4-Layer Isometric Architecture Stack (864..1040 diamonds, generous padding!) -->
    <g stroke="{t['ink_muted']}" stroke-opacity="0.45" stroke-width="1">
      <line x1="712" y1="68" x2="724" y2="68"/><line x1="718" y1="62" x2="718" y2="74"/>
      <line x1="1166" y1="362" x2="1178" y2="362"/><line x1="1172" y1="356" x2="1172" y2="368"/>
    </g>

    <!-- Central Vertical Spine -->
    <line x1="952" y1="70" x2="952" y2="352" stroke="{t['hairline_strong']}" stroke-width="1.2" stroke-dasharray="3 4"/>

    <!-- Layer 1 (Bottom): Systems & Data -->
    <g class="layer-1">
      <polygon points="952,282 1038,312 952,342 866,312" fill="{t['surface_elev']}" stroke="{t['hairline_strong']}" stroke-width="1.3"/>
      <line x1="1038" y1="312" x2="1068" y2="312" stroke="{t['hairline_strong']}" stroke-width="1"/>
      <circle cx="1038" cy="312" r="2.5" fill="{t['ink_muted']}"/>
      <text x="1076" y="306" class="mono" font-size="9.5" font-weight="700" fill="{t['ink_muted']}">01 / SYSTEMS</text>
      <text x="1076" y="322" class="sans" font-size="11.5" font-weight="600" fill="{t['ink_sec']}">Python · C · SQL</text>
    </g>

    <!-- Layer 2: On-Device Mobile -->
    <g class="layer-2">
      <polygon points="952,224 1038,254 952,284 866,254" fill="{t['surface_elev']}" stroke="{t['hairline_strong']}" stroke-width="1.3"/>
      <line x1="836" y1="254" x2="866" y2="254" stroke="{t['hairline_strong']}" stroke-width="1"/>
      <circle cx="866" cy="254" r="2.5" fill="{t['ink_muted']}"/>
      <text x="828" y="248" text-anchor="end" class="mono" font-size="9.5" font-weight="700" fill="{t['ink_muted']}">02 / MOBILE</text>
      <text x="828" y="264" text-anchor="end" class="sans" font-size="11.5" font-weight="600" fill="{t['ink_sec']}">Flutter · Drift</text>
    </g>

    <!-- Layer 3: Edge & Web Consoles -->
    <g class="layer-3">
      <polygon points="952,166 1038,196 952,226 866,196" fill="{t['teal_soft']}" stroke="{t['teal']}" stroke-width="1.4"/>
      <line x1="1038" y1="196" x2="1068" y2="196" stroke="{t['teal']}" stroke-width="1"/>
      <circle cx="1038" cy="196" r="2.5" fill="{t['teal']}"/>
      <text x="1076" y="190" class="mono" font-size="9.5" font-weight="700" fill="{t['teal']}">03 / EDGE</text>
      <text x="1076" y="206" class="sans" font-size="11.5" font-weight="600" fill="{t['ink']}">Workers · React</text>
    </g>

    <!-- Layer 4 (Top): Agentic AI Orchestration -->
    <g class="layer-4">
      <polygon points="952,106 1038,136 952,166 866,136" fill="{t['accent_soft']}" stroke="{t['accent']}" stroke-width="1.6"/>
      <line x1="836" y1="136" x2="866" y2="136" stroke="{t['accent']}" stroke-width="1"/>
      <circle cx="866" cy="136" r="2.8" fill="{t['accent']}"/>
      <text x="828" y="130" text-anchor="end" class="mono" font-size="9.5" font-weight="700" fill="{t['accent']}">04 / AGENTIC</text>
      <text x="828" y="146" text-anchor="end" class="sans" font-size="11.5" font-weight="700" fill="{t['ink']}">MCP · LangGraph</text>
      <text x="952" y="140" text-anchor="middle" class="mono" font-size="10.5" font-weight="700" letter-spacing="0.12em" fill="{t['ink']}">ANTARIK</text>
    </g>

    <!-- Traveling Data Pulse + Halo up the Central Spine -->
    <circle r="7" fill="{t['accent']}" fill-opacity="0.22">
      <animateMotion dur="3.4s" repeatCount="indefinite"><mpath href="#spinePath"/></animateMotion>
    </circle>
    <circle r="3.5" fill="{t['accent']}">
      <animateMotion dur="3.4s" repeatCount="indefinite"><mpath href="#spinePath"/></animateMotion>
    </circle>
  </g>

  <rect x="1" y="1" width="1198" height="398" rx="6" stroke="{t['hairline']}" stroke-width="1.2"/>
</svg>
"""


def build_rule(t: dict[str, str], mode: str) -> str:
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="24" viewBox="0 0 1200 24" fill="none" role="img" aria-label="Section rule ({mode})">
  <line x1="0" y1="12" x2="1200" y2="12" stroke="{t['hairline']}" stroke-width="1"/>
  <rect x="596" y="8" width="8" height="8" transform="rotate(45 600 12)" fill="{t['bg']}" stroke="{t['accent']}" stroke-width="1.4"/>
  <rect x="0" y="11" width="90" height="2" fill="{t['accent']}" opacity="0.85">
    <animate attributeName="x" values="-90;1200" dur="6.5s" repeatCount="indefinite"/>
    <animate attributeName="opacity" values="0;0.85;0.85;0" dur="6.5s" repeatCount="indefinite"/>
  </rect>
</svg>
"""


def build_panel_reaver(t: dict[str, str], mode: str) -> str:
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="390" height="310" viewBox="0 0 390 310" fill="none" role="img" aria-label="REAVER — MCP Lead Intelligence ({mode})">
  <title>REAVER — Universal MCP-First Autonomous Lead Intelligence</title>
  <defs>
    <clipPath id="revClip"><rect x="1" y="1" width="388" height="308" rx="6"/></clipPath>
    <path id="revFlow" d="M 48 186 L 342 186"/>
    <style>
      .disp {{ font-family: {FONT_DISPLAY}; }}
      .sans {{ font-family: {FONT_SANS}; }}
      .mono {{ font-family: {FONT_MONO}; }}
    </style>
  </defs>
  <g clip-path="url(#revClip)">
    <rect width="390" height="310" fill="{t['bg']}"/>
    <text x="26" y="54" class="disp" font-size="28" font-weight="700" fill="{t['ink']}">REAVER</text>
    <text x="364" y="50" text-anchor="end" class="mono" font-size="10" font-weight="700" fill="{t['accent']}">PINNED · TRACK D</text>
    <text x="26" y="86" class="sans" font-size="13.5" fill="{t['ink_sec']}">Universal MCP-first autonomous lead</text>
    <text x="26" y="105" class="sans" font-size="13.5" fill="{t['ink_sec']}">intelligence with LangGraph &amp; zero ML deps.</text>

    <!-- Live Sequential DAG Pipeline -->
    <rect x="26" y="136" width="338" height="100" rx="4" fill="{t['surface']}" stroke="{t['hairline']}"/>
    <line x1="48" y1="186" x2="342" y2="186" stroke="{t['hairline_strong']}" stroke-width="1.5" stroke-dasharray="4 4"/>

    <rect x="38" y="168" width="60" height="36" rx="3" fill="{t['surface_elev']}" stroke="{t['hairline_strong']}">
      <animate attributeName="stroke" values="{t['accent']};{t['hairline_strong']};{t['hairline_strong']}" keyTimes="0;0.25;1" dur="3.2s" repeatCount="indefinite"/>
    </rect>
    <text x="68" y="190" text-anchor="middle" class="mono" font-size="9.5" font-weight="700" fill="{t['ink']}">TARGET</text>

    <rect x="116" y="168" width="54" height="36" rx="3" fill="{t['accent_soft']}" stroke="{t['accent']}"/>
    <text x="143" y="190" text-anchor="middle" class="mono" font-size="9.5" font-weight="700" fill="{t['accent']}">MCP</text>

    <rect x="188" y="168" width="66" height="36" rx="3" fill="{t['teal_soft']}" stroke="{t['teal']}"/>
    <text x="221" y="190" text-anchor="middle" class="mono" font-size="9.5" font-weight="700" fill="{t['teal']}">GRAPH</text>

    <rect x="272" y="168" width="76" height="36" rx="3" fill="{t['surface_elev']}" stroke="{t['hairline_strong']}">
      <animate attributeName="stroke" values="{t['hairline_strong']};{t['hairline_strong']};{t['teal']}" keyTimes="0;0.75;1" dur="3.2s" repeatCount="indefinite"/>
    </rect>
    <text x="310" y="190" text-anchor="middle" class="mono" font-size="9.5" font-weight="700" fill="{t['ink']}">SQLITE</text>

    <circle r="6" fill="{t['accent']}" fill-opacity="0.25">
      <animateMotion dur="3.2s" repeatCount="indefinite"><mpath href="#revFlow"/></animateMotion>
    </circle>
    <circle r="3.5" fill="{t['accent']}">
      <animateMotion dur="3.2s" repeatCount="indefinite"><mpath href="#revFlow"/></animateMotion>
    </circle>

    <text x="26" y="274" class="mono" font-size="11" font-weight="600" fill="{t['teal']}">MCP 1.26 · Python 3.14 · 75/75 checks</text>
  </g>
  <rect x="1" y="1" width="388" height="308" rx="6" stroke="{t['hairline']}" stroke-width="1.2"/>
</svg>
"""


def build_panel_hedron(t: dict[str, str], mode: str) -> str:
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="390" height="310" viewBox="0 0 390 310" fill="none" role="img" aria-label="HEDRON — Sovereign Air-Gapped AI Workbench ({mode})">
  <title>HEDRON — Sovereign On-Premise Agentic AI Workbench</title>
  <defs>
    <clipPath id="hedClip"><rect x="1" y="1" width="388" height="308" rx="6"/></clipPath>
    <style>
      .disp {{ font-family: {FONT_DISPLAY}; }}
      .sans {{ font-family: {FONT_SANS}; }}
      .mono {{ font-family: {FONT_MONO}; }}
      .reticle {{ transform-box: fill-box; transform-origin: center; animation: rSpin 20s linear infinite; }}
      .reticle-rev {{ transform-box: fill-box; transform-origin: center; animation: rSpinRev 14s linear infinite; }}
      @keyframes rSpin {{ from {{ transform: rotate(0deg); }} to {{ transform: rotate(360deg); }} }}
      @keyframes rSpinRev {{ from {{ transform: rotate(360deg); }} to {{ transform: rotate(0deg); }} }}
    </style>
  </defs>
  <g clip-path="url(#hedClip)">
    <rect width="390" height="310" fill="{t['bg']}"/>
    <text x="26" y="54" class="disp" font-size="28" font-weight="700" fill="{t['ink']}">HEDRON</text>
    <text x="364" y="50" text-anchor="end" class="mono" font-size="10" font-weight="700" fill="{t['teal']}">SIH 2026 · OFFLINE</text>
    <text x="26" y="86" class="sans" font-size="13.5" fill="{t['ink_sec']}">Sovereign on-premise agentic workbench;</text>
    <text x="26" y="105" class="sans" font-size="13.5" fill="{t['ink_sec']}">zero outbound packets, verifiable output.</text>

    <!-- Sovereign Containment Vault -->
    <rect x="26" y="136" width="338" height="100" rx="4" fill="{t['surface']}" stroke="{t['hairline']}"/>
    <g>
      <circle cx="90" cy="186" r="35" stroke="{t['teal']}" stroke-opacity="0.45" stroke-width="1.3" stroke-dasharray="9 5" class="reticle"/>
      <circle cx="90" cy="186" r="28" stroke="{t['accent']}" stroke-opacity="0.4" stroke-width="1" stroke-dasharray="4 6" class="reticle-rev"/>
      <polygon points="90,162 111,174 111,198 90,210 69,198 69,174" fill="{t['teal_soft']}" stroke="{t['teal']}" stroke-width="1.5"/>
      <text x="90" y="190" text-anchor="middle" class="mono" font-size="9.5" font-weight="700" fill="{t['ink']}">0 NET</text>
    </g>
    <text x="146" y="172" class="mono" font-size="10.5" font-weight="700" fill="{t['ink']}">AIR-GAPPED RUNTIME</text>
    <text x="146" y="191" class="mono" font-size="10.5" fill="{t['ink_sec']}">Qwen · Ornith · GL-Kimi</text>
    <text x="146" y="210" class="mono" font-size="10.5" font-weight="600" fill="{t['teal']}">Proof: .docx / .xlsx</text>

    <text x="26" y="274" class="mono" font-size="11" font-weight="600" fill="{t['teal']}">Python · Local-First · Cable Unplugged</text>
  </g>
  <rect x="1" y="1" width="388" height="308" rx="6" stroke="{t['hairline']}" stroke-width="1.2"/>
</svg>
"""


def build_panel_astron(t: dict[str, str], mode: str) -> str:
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="390" height="310" viewBox="0 0 390 310" fill="none" role="img" aria-label="Astron — AI After Effects Copilot ({mode})">
  <title>Astron — AI-Powered After Effects Plugin</title>
  <defs>
    <clipPath id="astClip"><rect x="1" y="1" width="388" height="308" rx="6"/></clipPath>
    <style>
      .disp {{ font-family: {FONT_DISPLAY}; }}
      .sans {{ font-family: {FONT_SANS}; }}
      .mono {{ font-family: {FONT_MONO}; }}
      .playhead {{ animation: scrub 4.8s cubic-bezier(0.45, 0, 0.55, 1) infinite; }}
      @keyframes scrub {{ 0%, 100% {{ transform: translateX(0px); }} 50% {{ transform: translateX(224px); }} }}
    </style>
  </defs>
  <g clip-path="url(#astClip)">
    <rect width="390" height="310" fill="{t['bg']}"/>
    <text x="26" y="54" class="disp" font-size="28" font-weight="700" fill="{t['ink']}">Astron</text>
    <text x="364" y="50" text-anchor="end" class="mono" font-size="10" font-weight="700" fill="{t['ink_muted']}">ANTARIK-CO · CEP</text>
    <text x="26" y="86" class="sans" font-size="13.5" fill="{t['ink_sec']}">AI After Effects copilot executing 85</text>
    <text x="26" y="105" class="sans" font-size="13.5" fill="{t['ink_sec']}">ExtendScript commands across 12 modules.</text>

    <!-- Keyframe Timeline Scrubber -->
    <rect x="26" y="136" width="338" height="100" rx="4" fill="{t['surface']}" stroke="{t['hairline']}"/>
    <text x="40" y="159" class="mono" font-size="9" font-weight="700" fill="{t['ink_muted']}">SCALE</text>
    <line x1="98" y1="155" x2="346" y2="155" stroke="{t['hairline_strong']}" stroke-width="1"/>
    <polygon points="128,150 133,155 128,160 123,155" fill="{t['teal']}"/>
    <polygon points="274,150 279,155 274,160 269,155" fill="{t['teal']}"/>

    <text x="40" y="188" class="mono" font-size="9" font-weight="700" fill="{t['ink_muted']}">CASCADE</text>
    <line x1="98" y1="184" x2="346" y2="184" stroke="{t['hairline_strong']}" stroke-width="1"/>
    <polygon points="168,179 173,184 168,189 163,184" fill="{t['accent']}"/>
    <polygon points="312,179 317,184 312,189 307,184" fill="{t['accent']}"/>

    <text x="40" y="217" class="mono" font-size="9" font-weight="700" fill="{t['ink_muted']}">EASE</text>
    <line x1="98" y1="213" x2="346" y2="213" stroke="{t['hairline_strong']}" stroke-width="1"/>
    <polygon points="116,208 121,213 116,218 111,213" fill="{t['ink_sec']}"/>
    <polygon points="232,208 237,213 232,218 227,213" fill="{t['ink_sec']}"/>

    <g class="playhead">
      <line x1="98" y1="141" x2="98" y2="231" stroke="{t['accent']}" stroke-width="1.6"/>
      <polygon points="93,141 103,141 98,148" fill="{t['accent']}"/>
    </g>

    <text x="26" y="274" class="mono" font-size="11" font-weight="600" fill="{t['teal']}">React · TypeScript · Groq + Gemini</text>
  </g>
  <rect x="1" y="1" width="388" height="308" rx="6" stroke="{t['hairline']}" stroke-width="1.2"/>
</svg>
"""


def build_featured_stratagrid(t: dict[str, str], mode: str) -> str:
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="270" viewBox="0 0 1200 270" fill="none" role="img" aria-label="StrataGrid — Order-to-Cash Margin Console ({mode})">
  <title>StrataGrid — SolutionMesh OS</title>
  <defs>
    <clipPath id="strataClip"><rect x="1" y="1" width="1198" height="268" rx="6"/></clipPath>
    <path id="strataPath" d="M 624 202 C 700 198, 760 190, 824 164 C 890 138, 970 96, 1144 82"/>
    <style>
      .disp {{ font-family: {FONT_DISPLAY}; }}
      .sans {{ font-family: {FONT_SANS}; }}
      .mono {{ font-family: {FONT_MONO}; }}
      .curve-anim {{ stroke-dasharray: 560; animation: drawCurve 6s cubic-bezier(0.22, 1, 0.36, 1) infinite; }}
      @keyframes drawCurve {{
        0% {{ stroke-dashoffset: 560; }}
        45%, 85% {{ stroke-dashoffset: 0; }}
        100% {{ stroke-dashoffset: 560; }}
      }}
    </style>
  </defs>

  <g clip-path="url(#strataClip)">
    <rect width="1200" height="270" fill="{t['bg']}"/>
    <line x1="580" y1="0" x2="580" y2="270" stroke="{t['hairline']}" stroke-width="1"/>

    <!-- Left Editorial Summary (cleanly spaced title + subtitle) -->
    <text x="40" y="38" class="mono" font-size="10.5" font-weight="700" letter-spacing="0.12em" fill="{t['teal']}">CLOUDFLARE WORKERS  ·  FEATURED SYSTEM (I-HACK)</text>
    <text x="40" y="76" class="disp" font-size="34" font-weight="700" fill="{t['ink']}">StrataGrid</text>
    <text x="234" y="74" class="mono" font-size="13" font-weight="600" fill="{t['ink_muted']}">·  SolutionMesh OS</text>

    <text x="40" y="112" class="sans" font-size="14.5" fill="{t['ink_sec']}">B2B revenue-expansion &amp; order-to-cash governance console.</text>
    <text x="40" y="134" class="sans" font-size="14.5" fill="{t['ink_sec']}">Stitches 12 raw ERP feeds into DPDP-masked entity graphs,</text>
    <text x="40" y="156" class="sans" font-size="14.5" fill="{t['ink_sec']}">enforces a hard 18.5% gross-margin gate, and runs a 48h SLA.</text>

    <g transform="translate(40, 192)">
      <line x1="0" y1="0" x2="500" y2="0" stroke="{t['hairline']}" stroke-width="1"/>
      <text x="0" y="24" class="mono" font-size="10" font-weight="700" fill="{t['ink_muted']}">MARGIN SHIFT</text>
      <text x="0" y="46" class="mono" font-size="15" font-weight="700" fill="{t['teal']}">16.2% → 33.5%</text>

      <text x="172" y="24" class="mono" font-size="10" font-weight="700" fill="{t['ink_muted']}">ARBITRATION</text>
      <text x="172" y="46" class="mono" font-size="15" font-weight="700" fill="{t['ink']}">65 / 35 · 48h</text>

      <text x="336" y="24" class="mono" font-size="10" font-weight="700" fill="{t['ink_muted']}">STACK</text>
      <text x="336" y="46" class="mono" font-size="14" font-weight="700" fill="{t['ink']}">React 19 · TS · Py</text>
    </g>

    <!-- Right Ledger Visualization: Margin Gate Crossing -->
    <rect x="580" y="0" width="620" height="270" fill="{t['surface']}"/>
    <text x="616" y="36" class="mono" font-size="10.5" font-weight="700" letter-spacing="0.1em" fill="{t['ink_muted']}">COMPULSORY 18.5% MARGIN GATE SIMULATION</text>

    <line x1="616" y1="74" x2="1156" y2="74" stroke="{t['hairline']}" stroke-width="1"/>
    <line x1="616" y1="120" x2="1156" y2="120" stroke="{t['hairline']}" stroke-width="1"/>
    <line x1="616" y1="214" x2="1156" y2="214" stroke="{t['hairline_strong']}" stroke-width="1"/>

    <!-- 18.5% Threshold Line -->
    <line x1="616" y1="164" x2="1156" y2="164" stroke="{t['accent']}" stroke-width="1.5" stroke-dasharray="6 4"/>
    <rect x="616" y="152" width="128" height="20" rx="3" fill="{t['accent_soft']}" stroke="{t['accent']}" stroke-width="1"/>
    <text x="680" y="166" text-anchor="middle" class="mono" font-size="9.5" font-weight="700" fill="{t['accent']}">18.5% GM FLOOR</text>

    <use href="#strataPath" stroke="{t['hairline_strong']}" stroke-width="2"/>
    <use href="#strataPath" stroke="{t['teal']}" stroke-width="3" stroke-linecap="round" class="curve-anim"/>

    <!-- Live Tracing Dot along Margin Trajectory -->
    <circle r="4.5" fill="{t['accent']}">
      <animateMotion dur="6s" repeatCount="indefinite"><mpath href="#strataPath"/></animateMotion>
    </circle>

    <circle cx="662" cy="199" r="5" fill="{t['accent']}"/>
    <text x="662" y="234" text-anchor="middle" class="mono" font-size="10" font-weight="700" fill="{t['accent']}">6.3% BOX (BLOCKED)</text>

    <circle cx="824" cy="164" r="5" fill="{t['bg']}" stroke="{t['accent']}" stroke-width="2"/>
    <text x="844" y="182" class="mono" font-size="9.5" font-weight="700" fill="{t['ink_muted']}">ARR ATTACHED</text>

    <circle cx="1144" cy="82" r="5.5" fill="{t['teal']}">
      <animate attributeName="r" values="4.5;7.5;4.5" dur="2.4s" repeatCount="indefinite"/>
    </circle>
    <text x="1144" y="64" text-anchor="end" class="mono" font-size="10.5" font-weight="700" fill="{t['teal']}">33.5% BLENDED GM (CLEARED)</text>
  </g>

  <rect x="1" y="1" width="1198" height="268" rx="6" stroke="{t['hairline']}" stroke-width="1.2"/>
</svg>
"""


def build_duo_equinox(t: dict[str, str], mode: str) -> str:
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="590" height="270" viewBox="0 0 590 270" fill="none" role="img" aria-label="Equinox — On-Device UPI Intelligence ({mode})">
  <title>Equinox — Scan. Remember. Save.</title>
  <defs>
    <clipPath id="eqClip"><rect x="1" y="1" width="588" height="268" rx="6"/></clipPath>
    <style>
      .disp {{ font-family: {FONT_DISPLAY}; }}
      .sans {{ font-family: {FONT_SANS}; }}
      .mono {{ font-family: {FONT_MONO}; }}
    </style>
  </defs>

  <g clip-path="url(#eqClip)">
    <rect width="590" height="270" fill="{t['bg']}"/>
    <text x="28" y="36" class="mono" font-size="10" font-weight="700" letter-spacing="0.12em" fill="{t['teal']}">FLUTTER 3.47  ·  ZERO CLOUD</text>
    <text x="28" y="70" class="disp" font-size="28" font-weight="700" fill="{t['ink']}">Equinox</text>
    <text x="28" y="102" class="sans" font-size="13.5" fill="{t['ink_sec']}">Private UPI expense intelligence.</text>
    <text x="28" y="122" class="sans" font-size="13.5" fill="{t['ink_sec']}">Scan, categorize, and budget</text>
    <text x="28" y="142" class="sans" font-size="13.5" fill="{t['ink_sec']}">100% locally via Drift SQLite.</text>

    <line x1="28" y1="210" x2="340" y2="210" stroke="{t['hairline']}" stroke-width="1"/>
    <text x="28" y="234" class="mono" font-size="11" font-weight="600" fill="{t['ink_muted']}">Dart 3.13 · Riverpod · Material 3</text>
    <text x="28" y="252" class="mono" font-size="11" font-weight="700" fill="{t['teal']}">57/57 unit &amp; integration tests</text>

    <!-- Right Tactile UPI Scan Frame -->
    <rect x="372" y="26" width="190" height="218" rx="12" fill="{t['surface']}" stroke="{t['hairline_strong']}" stroke-width="1.3"/>
    <rect x="394" y="46" width="146" height="96" rx="6" fill="{t['surface_elev']}" stroke="{t['hairline']}"/>
    <path d="M 412 68 L 412 58 L 422 58 M 512 58 L 522 58 L 522 68 M 412 120 L 412 130 L 422 130 M 512 130 L 522 130 L 522 120" stroke="{t['ink']}" stroke-width="2" stroke-linecap="round"/>

    <!-- Animated Scan Laser Beam -->
    <line x1="414" y1="64" x2="520" y2="64" stroke="{t['accent']}" stroke-width="2">
      <animate attributeName="y1" values="64;124;64" dur="3.2s" calcMode="spline" keySplines="0.45 0 0.55 1;0.45 0 0.55 1" repeatCount="indefinite"/>
      <animate attributeName="y2" values="64;124;64" dur="3.2s" calcMode="spline" keySplines="0.45 0 0.55 1;0.45 0 0.55 1" repeatCount="indefinite"/>
    </line>

    <!-- Animated Weekly Cadence Bars -->
    <text x="394" y="164" class="mono" font-size="9.5" font-weight="700" fill="{t['ink_muted']}">ON-DEVICE LEDGER</text>
    <rect x="396" y="198" width="14" height="26" rx="2" fill="{t['teal']}" fill-opacity="0.45">
      <animate attributeName="height" values="18;30;18" dur="3.2s" repeatCount="indefinite"/>
      <animate attributeName="y" values="206;194;206" dur="3.2s" repeatCount="indefinite"/>
    </rect>
    <rect x="418" y="186" width="14" height="38" rx="2" fill="{t['teal']}" fill-opacity="0.65">
      <animate attributeName="height" values="26;42;26" dur="3.2s" begin="0.2s" repeatCount="indefinite"/>
      <animate attributeName="y" values="198;182;198" dur="3.2s" begin="0.2s" repeatCount="indefinite"/>
    </rect>
    <rect x="440" y="192" width="14" height="32" rx="2" fill="{t['teal']}" fill-opacity="0.55">
      <animate attributeName="height" values="22;36;22" dur="3.2s" begin="0.4s" repeatCount="indefinite"/>
      <animate attributeName="y" values="202;188;202" dur="3.2s" begin="0.4s" repeatCount="indefinite"/>
    </rect>
    <rect x="462" y="176" width="14" height="48" rx="2" fill="{t['teal']}" fill-opacity="0.85">
      <animate attributeName="height" values="34;50;34" dur="3.2s" begin="0.6s" repeatCount="indefinite"/>
      <animate attributeName="y" values="190;174;190" dur="3.2s" begin="0.6s" repeatCount="indefinite"/>
    </rect>
    <rect x="484" y="182" width="14" height="42" rx="2" fill="{t['accent']}">
      <animate attributeName="height" values="30;46;30" dur="3.2s" begin="0.8s" repeatCount="indefinite"/>
      <animate attributeName="y" values="194;178;194" dur="3.2s" begin="0.8s" repeatCount="indefinite"/>
    </rect>
    <rect x="506" y="172" width="14" height="52" rx="2" fill="{t['teal']}">
      <animate attributeName="height" values="38;54;38" dur="3.2s" begin="1.0s" repeatCount="indefinite"/>
      <animate attributeName="y" values="186;170;186" dur="3.2s" begin="1.0s" repeatCount="indefinite"/>
    </rect>
    <line x1="394" y1="228" x2="540" y2="228" stroke="{t['hairline_strong']}" stroke-width="1"/>
  </g>
  <rect x="1" y="1" width="588" height="268" rx="6" stroke="{t['hairline']}" stroke-width="1.2"/>
</svg>
"""


def build_duo_voicecontract(t: dict[str, str], mode: str) -> str:
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="590" height="270" viewBox="0 0 590 270" fill="none" role="img" aria-label="VoiceContract — Autonomous Legal Grid ({mode})">
  <title>VoiceContract — Autonomous Legal Grid</title>
  <defs>
    <clipPath id="vcClip"><rect x="1" y="1" width="588" height="268" rx="6"/></clipPath>
    <style>
      .disp {{ font-family: {FONT_DISPLAY}; }}
      .sans {{ font-family: {FONT_SANS}; }}
      .mono {{ font-family: {FONT_MONO}; }}
      .wave {{ stroke-dasharray: 220; animation: wFlow 3.6s linear infinite; }}
      @keyframes wFlow {{ from {{ stroke-dashoffset: 220; }} to {{ stroke-dashoffset: 0; }} }}
    </style>
  </defs>

  <g clip-path="url(#vcClip)">
    <rect width="590" height="270" fill="{t['bg']}"/>
    <text x="28" y="36" class="mono" font-size="10" font-weight="700" letter-spacing="0.12em" fill="{t['accent']}">BUILDATHON  ·  AUTONOMOUS LEGAL GRID</text>
    <text x="28" y="70" class="disp" font-size="28" font-weight="700" fill="{t['ink']}">VoiceContract</text>
    <text x="28" y="102" class="sans" font-size="13.5" fill="{t['ink_sec']}">Intercepts live or recorded calls</text>
    <text x="28" y="122" class="sans" font-size="13.5" fill="{t['ink_sec']}">and mints cryptographically verified</text>
    <text x="28" y="142" class="sans" font-size="13.5" fill="{t['ink_sec']}">MSA, Invoice &amp; PO instruments.</text>

    <line x1="28" y1="210" x2="328" y2="210" stroke="{t['hairline']}" stroke-width="1"/>
    <text x="28" y="234" class="mono" font-size="11" font-weight="600" fill="{t['ink_muted']}">TypeScript · Python · PL/pgSQL</text>
    <text x="28" y="252" class="mono" font-size="11" font-weight="700" fill="{t['accent']}">voicecontract.vercel.app</text>

    <!-- Right Acoustic Speech -> Legal Trinity Pipeline (cleanly spaced labels!) -->
    <rect x="348" y="26" width="218" height="218" rx="6" fill="{t['surface']}" stroke="{t['hairline']}"/>

    <text x="366" y="48" class="mono" font-size="9.5" font-weight="700" fill="{t['ink_muted']}">AUDIO STREAM</text>
    <path d="M 366 74 Q 378 54, 390 74 T 414 74 T 438 74 T 462 74 T 486 74 T 510 74 T 534 74" stroke="{t['hairline_strong']}" stroke-width="2" fill="none"/>
    <path d="M 366 74 Q 378 54, 390 74 T 414 74 T 438 74 T 462 74 T 486 74 T 510 74 T 534 74" stroke="{t['accent']}" stroke-width="2" fill="none" class="wave"/>

    <line x1="457" y1="92" x2="457" y2="116" stroke="{t['ink_muted']}" stroke-width="1.2" stroke-dasharray="3 3"/>

    <!-- Minted Legal Trinity Sheets (ample gap between title & badge) -->
    <rect x="366" y="122" width="182" height="30" rx="3" fill="{t['surface_elev']}" stroke="{t['hairline_strong']}"/>
    <text x="378" y="141" class="mono" font-size="10.5" font-weight="700" fill="{t['ink']}">01 · MSA</text>
    <text x="536" y="141" text-anchor="end" class="mono" font-size="9.5" font-weight="700" fill="{t['teal']}">SIGNED</text>

    <rect x="366" y="160" width="182" height="30" rx="3" fill="{t['surface_elev']}" stroke="{t['hairline_strong']}"/>
    <text x="378" y="179" class="mono" font-size="10.5" font-weight="700" fill="{t['ink']}">02 · INVOICE</text>
    <text x="536" y="179" text-anchor="end" class="mono" font-size="9.5" font-weight="700" fill="{t['teal']}">MINTED</text>

    <rect x="366" y="198" width="182" height="30" rx="3" fill="{t['surface_elev']}" stroke="{t['hairline_strong']}"/>
    <text x="378" y="217" class="mono" font-size="10.5" font-weight="700" fill="{t['ink']}">03 · ORDER (PO)</text>
    <text x="536" y="217" text-anchor="end" class="mono" font-size="9.5" font-weight="700" fill="{t['teal']}">VERIFIED</text>
  </g>
  <rect x="1" y="1" width="588" height="268" rx="6" stroke="{t['hairline']}" stroke-width="1.2"/>
</svg>
"""


def build_footer(t: dict[str, str], mode: str) -> str:
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="104" viewBox="0 0 1200 104" fill="none" role="img" aria-label="Footer colophon — Pradip Lalpura ({mode})">
  <defs>
    <clipPath id="footClip"><rect x="1" y="1" width="1198" height="102" rx="6"/></clipPath>
  </defs>
  <g clip-path="url(#footClip)">
    <rect width="1200" height="104" fill="{t['surface']}"/>
    <line x1="0" y1="1" x2="1200" y2="1" stroke="{t['hairline']}" stroke-width="1"/>
    <rect x="0" y="0" width="140" height="2.5" fill="{t['accent']}">
      <animate attributeName="x" values="-140;1200" dur="8s" repeatCount="indefinite"/>
    </rect>
    <text x="600" y="48" text-anchor="middle" font-family="{FONT_DISPLAY}" font-size="20" font-weight="700" fill="{t['ink']}">Pradip Lalpura</text>
    <text x="600" y="74" text-anchor="middle" font-family="{FONT_MONO}" font-size="11" font-weight="600" letter-spacing="0.14em" fill="{t['ink_muted']}">AHMEDABAD  ·  FOUNDER &amp; CTO, ANTARIK  ·  AUTONOMOUS &amp; LOCAL-FIRST SOFTWARE</text>
  </g>
  <rect x="1" y="1" width="1198" height="102" rx="6" stroke="{t['hairline']}" stroke-width="1.2"/>
</svg>
"""


def main() -> None:
    ASSETS_DIR.mkdir(parents=True, exist_ok=True)
    builders = {
        "hero": build_hero,
        "rule": build_rule,
        "panel-reaver": build_panel_reaver,
        "panel-hedron": build_panel_hedron,
        "panel-astron": build_panel_astron,
        "featured-stratagrid": build_featured_stratagrid,
        "duo-equinox": build_duo_equinox,
        "duo-voicecontract": build_duo_voicecontract,
        "footer": build_footer,
    }
    for mode, tokens in THEMES.items():
        for name, fn in builders.items():
            out = ASSETS_DIR / f"{name}-{mode}.svg"
            out.write_text(fn(tokens, mode), encoding="utf-8")
            print(f"Wrote {out.name}")


if __name__ == "__main__":
    main()
