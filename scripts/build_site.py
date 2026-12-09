"""Render the static GitHub Pages site from the research record."""

from html import escape
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
FONT = "https://fonts.googleapis.com/css2?family=IBM+Plex+Mono:wght@400;500&family=Source+Sans+3:ital,wght@0,400;0,600;1,400&display=swap"


def inline(text: str) -> str:
    safe = escape(text)
    return re.sub(r"\*(.+?)\*", r"<em>\1</em>", safe)


def paras(items: list[str]) -> str:
    return "\n".join(f"<p>{inline(item)}</p>" for item in items)


def parse_score(text: str) -> float | None:
    cleaned = text.strip().replace(",", "").replace("%", "").replace("+", "")
    unit = cleaned.find(" ")
    if unit != -1:
        cleaned = cleaned[:unit]
    try:
        return float(cleaned)
    except ValueError:
        return None


def best_cells(section: dict) -> set[tuple[int, int]]:
    if section.get("best_cells"):
        return {(int(row), int(col)) for row, col in section["best_cells"]}

    goal = section.get("score_goal", "max")
    marked: set[tuple[int, int]] = set()

    def mark_winners(candidates: list[tuple[float, int, int]]) -> None:
        if not candidates:
            return
        target = min(v for v, _, _ in candidates) if goal == "min" else max(v for v, _, _ in candidates)
        for value, row, col in candidates:
            if value == target:
                marked.add((row, col))

    if "score_cols" in section:
        for row_index, row in enumerate(section["rows"]):
            candidates = []
            for col in section["score_cols"]:
                value = parse_score(row[col])
                if value is not None:
                    candidates.append((value, row_index, col))
            mark_winners(candidates)
        return marked

    if "compare_rows" in section:
        cfg = section["compare_rows"]
        score_cols = cfg["score_cols"]
        key_col = cfg.get("key_col")
        groups: dict[object, list[int]] = {}
        for row_index, row in enumerate(section["rows"]):
            key = row[key_col] if key_col is not None else "__all__"
            groups.setdefault(key, []).append(row_index)
        for row_indexes in groups.values():
            for col in score_cols:
                candidates = []
                for row_index in row_indexes:
                    value = parse_score(section["rows"][row_index][col])
                    if value is not None:
                        candidates.append((value, row_index, col))
                mark_winners(candidates)
        return marked

    return marked


KSAS_SESSION = "https://ksas.or.kr/proceedings/2025a/SessionPaperList.asp?code=2233"
KSAS_PDF = "https://ksas.or.kr/proceedings/2025a/data/%EC%B2%A8%EB%B6%804.%202025%EB%85%84%EB%8F%84%EC%B6%98%EA%B3%84%ED%95%99%EC%88%A0%EB%8C%80%ED%9A%8C_%EB%85%BC%EB%AC%B8%EC%A7%91_All.pdf"
SCHOLAR = "https://scholar.google.com/citations?user=o3Ga1UEAAAAJ&hl=en"


def scholar_cite(citation_id: str) -> str:
    return (
        "https://scholar.google.com/citations?view_op=view_citation&hl=en"
        f"&user=o3Ga1UEAAAAJ&citation_for_view=o3Ga1UEAAAAJ:{citation_id}"
    )


def dbpia(node_id: str) -> str:
    return f"https://www.dbpia.co.kr/journal/articleDetail?nodeId={node_id}"


KAU = "https://kau.ac.kr/english/index/main.php"
LAB = "https://atmcl.kau.ac.kr/"
LAB_NEWS = "https://atmcl.kau.ac.kr/board/news"
SKT = "https://www.sktelecom.com/"


def org_html(setting: str) -> str:
    if setting == "Korea Aerospace University":
        return f'<a href="{KAU}">Korea Aerospace University</a>'
    if setting == "SK Telecom, UAM Tech":
        return f'<a href="{SKT}">SK Telecom</a>, UAM Tech'
    return escape(setting)


def layout(title: str, description: str, body: str, *, home: bool = False) -> str:
    full = title if title.endswith("Nahyun Kim") else f"{title} · Nahyun Kim"
    name = (
        f'<h1 class="name"><a href="/">Nahyun Kim</a></h1>'
        if home
        else '<p class="name"><a href="/">Nahyun Kim</a></p>'
    )
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{escape(full)}</title>
  <meta name="description" content="{escape(description)}">
  <link rel="icon" href="/assets/icon.svg" type="image/svg+xml">
  <script>
    try {{
      var stored = localStorage.getItem("theme");
      var theme = stored || (matchMedia("(prefers-color-scheme: light)").matches ? "light" : "dark");
      document.documentElement.setAttribute("data-theme", theme);
    }} catch (e) {{}}
  </script>
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="{FONT}" rel="stylesheet">
  <link rel="stylesheet" href="/assets/styles.css?v=19">
</head>
<body>
  <a class="skip" href="#content">Skip to content</a>
  <header class="topbar">
    <a class="brand" href="/">Nahyun Kim</a>
    <nav class="jump" aria-label="Sections">
      <a href="/#about">About</a>
      <a href="/#publications">Publications</a>
      <a href="/#projects">Projects</a>
      <a href="/#awards">Awards</a>
      <a href="/#patent">Patent</a>
      <a href="/cv/Nahyun_Kim_CV.pdf">CV</a>
    </nav>
    <button type="button" class="theme-toggle" id="theme-toggle" aria-label="Switch to dark mode">
      <span class="theme-toggle-icons" aria-hidden="true">
        <svg class="icon-sun" viewBox="0 0 24 24"><circle cx="12" cy="12" r="4" fill="none" stroke="currentColor" stroke-width="1.7"/><path d="M12 2.5v2M12 19.5v2M4.05 4.05l1.4 1.4M18.55 18.55l1.4 1.4M2.5 12h2M19.5 12h2M4.05 19.95l1.4-1.4M18.55 5.45l1.4-1.4" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round"/></svg>
        <svg class="icon-moon" viewBox="0 0 24 24"><path fill="currentColor" d="M20.2 14.1A7.8 7.8 0 0 1 9.9 3.8 6.7 6.7 0 1 0 20.2 14.1z"/></svg>
      </span>
    </button>
  </header>
  <div class="page">
    <aside class="side">
      <a class="avatar-link" href="/"><img class="avatar" src="/figures/portrait-avatar.jpg" width="158" height="158" alt="Portrait of Nahyun Kim" decoding="async"></a>
      {name}
      <p class="role">
        <a class="role-mark kau-logo" href="{KAU}" aria-label="Korea Aerospace University">
          <img class="for-light" src="/figures/kau-wordmark-light.png" width="45" height="21" alt="">
          <img class="for-dark" src="/figures/kau-wordmark-dark.png" width="45" height="21" alt="">
        </a>
        <span class="role-text">Research Assistant, <a href="{LAB}">ATMCL</a></span>
      </p>
      <p class="role">
        <span class="role-mark brand-logo">
          <img class="for-light" src="/figures/aeronity-light.png" width="72" height="23" alt="Aeronity">
          <img class="for-dark" src="/figures/aeronity-dark.png" width="72" height="23" alt="Aeronity">
        </span>
        <span class="role-text">AI Engineer, Co-founder</span>
      </p>
      <ul class="side-list">
        <li><a href="mailto:gim393965@gmail.com"><svg viewBox="0 0 24 24" aria-hidden="true"><rect x="3" y="5.5" width="18" height="13" rx="1.5" fill="none" stroke="currentColor" stroke-width="1.8"/><path d="M4 7l8 6 8-6" fill="none" stroke="currentColor" stroke-width="1.8"/></svg><span>gim393965@gmail.com</span></a></li>
        <li><a href="mailto:knh1012@kau.kr"><svg viewBox="0 0 24 24" aria-hidden="true"><rect x="3" y="5.5" width="18" height="13" rx="1.5" fill="none" stroke="currentColor" stroke-width="1.8"/><path d="M4 7l8 6 8-6" fill="none" stroke="currentColor" stroke-width="1.8"/></svg><span>knh1012@kau.kr</span></a></li>
        <li><a href="https://github.com/knh1012"><svg viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M12 .297c-6.63 0-12 5.373-12 12 0 5.303 3.438 9.8 8.205 11.385.6.113.82-.258.82-.577 0-.285-.01-1.04-.015-2.04-3.338.724-4.042-1.61-4.042-1.61C4.422 18.07 3.633 17.7 3.633 17.7c-1.087-.744.084-.729.084-.729 1.205.084 1.838 1.236 1.838 1.236 1.07 1.835 2.809 1.305 3.495.998.108-.776.417-1.305.76-1.605-2.665-.3-5.466-1.332-5.466-5.93 0-1.31.465-2.38 1.235-3.22-.135-.303-.54-1.523.105-3.176 0 0 1.005-.322 3.3 1.23.96-.267 1.98-.399 3-.405 1.02.006 2.04.138 3 .405 2.28-1.552 3.285-1.23 3.285-1.23.645 1.653.24 2.873.12 3.176.765.84 1.23 1.91 1.23 3.22 0 4.61-2.805 5.625-5.475 5.92.42.36.81 1.096.81 2.22 0 1.606-.015 2.896-.015 3.286 0 .315.21.69.825.57C20.565 22.092 24 17.592 24 12.297c0-6.627-5.373-12-12-12"/></svg><span>GitHub</span></a></li>
        <li><a href="https://www.linkedin.com/in/knhjnx1012/?locale=en-US"><svg viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M19.75 3H4.25A1.25 1.25 0 0 0 3 4.25v15.5A1.25 1.25 0 0 0 4.25 21h15.5A1.25 1.25 0 0 0 21 19.75V4.25A1.25 1.25 0 0 0 19.75 3zM8.34 18.34H5.67V9.75h2.67zm-1.34-9.7a1.55 1.55 0 1 1 0-3.1 1.55 1.55 0 0 1 0 3.1zm11.33 9.7h-2.67v-4.46c0-1.25-.45-2.1-1.57-2.1-.86 0-1.37.58-1.59 1.14-.08.2-.1.48-.1.76v4.66H9.73s.04-7.56 0-8.34h2.67v1.18c.35-.55 1-1.33 2.42-1.33 1.77 0 3.1 1.16 3.1 3.64z"/></svg><span>LinkedIn</span></a></li>
        <li><a href="{SCHOLAR}"><svg viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M12 3 1.5 9 12 15l8.2-4.5V16h2V9L12 3zM6.5 13.2V16L12 19l5.5-3v-2.8L12 16.4 6.5 13.2z"/></svg><span>Google Scholar</span></a></li>
        <li><a href="https://knh-jnx.tistory.com/"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M6 3.5h8.2L19 8.2V20.5H6z" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round"/><path d="M14 3.5V8h5.2M8.5 12.5h7M8.5 16h5" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/></svg><span>Blog</span></a></li>
      </ul>
    </aside>
    <main id="content">
{body}
    </main>
  </div>
  <script>
    (function () {{
      var btn = document.getElementById("theme-toggle");
      function label() {{
        var light = document.documentElement.getAttribute("data-theme") === "light";
        btn.setAttribute("aria-label", light ? "Switch to dark mode" : "Switch to light mode");
      }}
      label();
      btn.addEventListener("click", function () {{
        var next = document.documentElement.getAttribute("data-theme") === "light" ? "dark" : "light";
        document.documentElement.setAttribute("data-theme", next);
        try {{ localStorage.setItem("theme", next); }} catch (e) {{}}
        label();
      }});
    }})();
  </script>
</body>
</html>
"""


def _heading(title: str, level: str) -> str:
    return f"<{level}>{escape(title)}</{level}>" if title else ""


def render_piece(section: dict, *, top: bool) -> str:
    kind = section["type"]
    heading = _heading(section.get("title") or "", "h2" if top else "h3")
    if kind == "group":
        inner = "".join(render_piece(part, top=False) for part in section["parts"])
        return f'<section class="block">{heading}<div class="parts">{inner}</div></section>'
    if kind == "prose":
        return f"{heading}{paras(section['body'])}"
    if kind == "bullets":
        items = "\n".join(f"<li>{inline(item)}</li>" for item in section["items"])
        return f"{heading}<ul>{items}</ul>"
    if kind == "steps":
        items = "\n".join(
            f'<li><strong>{escape(step["title"])}</strong>{inline(step["body"])}</li>'
            for step in section["items"]
        )
        return f"{heading}<ol class=\"steps\">{items}</ol>"
    if kind == "table":
        heads = "".join(f"<th>{escape(col)}</th>" for col in section["columns"])
        winners = best_cells(section)
        rows = []
        for row_index, row in enumerate(section["rows"]):
            cells = []
            for col_index, cell in enumerate(row):
                cls = ' class="best"' if (row_index, col_index) in winners else ""
                cells.append(f"<td{cls}>{escape(cell)}</td>")
            rows.append(f"<tr>{''.join(cells)}</tr>")
        wrap = "table-wrap wrap" if section.get("wrap") else "table-wrap"
        caption = section.get("caption")
        caption_html = f'<p class="caption">{inline(caption)}</p>' if caption else ""
        return (
            f'{heading}<div class="{wrap}"><table><thead><tr>{heads}</tr></thead>'
            f"<tbody>{''.join(rows)}</tbody></table></div>"
            f"{caption_html}"
        )
    if kind == "pair":
        cards = []
        for item in section["items"]:
            cards.append(
                f'<article><p class="eyebrow">{escape(item["label"])}</p>'
                f'<h3>{escape(item["title"])}</h3>'
                f'<p>{inline(item["body"])}</p></article>'
            )
        return f'{heading}<div class="split">{"".join(cards)}</div>'
    if kind == "figures":
        figures = []
        for figure in section["items"]:
            klass = f' class="{escape(figure["class"])}"' if figure.get("class") else ""
            figures.append(
                f'<figure{klass}><img src="{escape(figure["src"])}" alt="{escape(figure["alt"])}">'
                f'<figcaption>{inline(figure["caption"])}</figcaption></figure>'
            )
        return f"{heading}{''.join(figures)}"
    if kind == "note":
        return f'{heading}<aside class="callout"><p>{inline(section["body"])}</p></aside>'
    raise ValueError(f"Unknown section type: {kind}")


def render_sections(sections: list[dict]) -> str:
    blocks = []
    for section in sections:
        piece = render_piece(section, top=True)
        if section["type"] == "group":
            blocks.append(piece)
        elif section["type"] == "figures":
            blocks.append(f'<div class="block">{piece}</div>')
        else:
            blocks.append(f'<section class="block">{piece}</section>')
    return "\n".join(blocks)


def research_page(page: dict) -> str:
    tags = "".join(f"<li>{escape(tag)}</li>" for tag in page["tags"])
    paper = page.get("paper")
    paper_html = ""
    if paper:
        links = paper.get("links") or []
        record = next((href for label, href in links if label == "DBpia"), "")
        venue = ""
        if paper.get("venue"):
            venue_text = escape(paper["venue"])
            venue = (
                f'<p class="where"><a href="{record}">{venue_text}</a></p>'
                if record
                else f"<p class=\"where\">{venue_text}</p>"
            )
        paper_html = f"""
        <p class="paper-line">{escape(paper["authors"])}</p>
        {venue}
        """
    role_text = page.get("role_text") or ""
    role_html = f'<p class="role-note">{inline(role_text)}</p>' if role_text else ""
    body = f"""
    <article class="study">
      <button class="back-btn" type="button" aria-label="Back">
        <svg viewBox="0 0 24 24" aria-hidden="true"><path d="M15 5 L8 12 L15 19" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/></svg>
      </button>
      <script>
        (function () {{
          var btn = document.querySelector(".back-btn");
          if (!btn) return;
          btn.addEventListener("click", function () {{
            var same = false;
            try {{
              same = document.referrer && new URL(document.referrer).origin === location.origin;
            }} catch (e) {{}}
            if (same) history.back();
            else location.href = "/";
          }});
        }})();
      </script>
      <h1>{escape(page["title"])}</h1>
      {paper_html}
      {role_html}
      <ul class="chips">{tags}</ul>
      {render_sections(page["sections"])}
    </article>
    """
    return layout(page["title"], page["description"], body)


RESEARCH = [
    {
        "slug": "sa4at",
        "title": "Tool Augmented LLM Agent Based TMA Air Traffic Situation Awareness",
        "nav": "SA4AT",
        "kicker": "Master's research",
        "period": "April 2026 – October 2026",
        "setting": "Korea Aerospace University",
        "role": "The whole thesis: task, prompts, tools, dataset, and evaluation",
        "card": "Aircraft-state score rose 91.3% against a raw-track baseline. The same comparison exposed a failure on all-normal scenarios.",
        "metric": "+91.3% M2 vs. raw tracks",
        "cover": "/figures/sa4at-map.png",
        "cover_alt": "Rendered arrival tracks inside the Jeju terminal area",
        "description": "A tool-augmented language-model agent for terminal-area situation awareness, with an expert-labeled evaluation of accuracy and robustness.",
        "summary": "Can a tool-using language model identify abnormal aircraft and brief the traffic picture in a terminal area, and can the evaluation show where that system still fails?",
        "role_text": "This thesis is my own work, from the problem statement through the evaluation. I formulated terminal-area situation awareness as a comprehension task, designed the prompts and the supporting tools, built the 45-scenario set, and measured both accuracy and robustness.",
        "tags": ["Situation Awareness", "AI Agent", "Prompting", "Tool calling", "ADS-B Data", "Flight Monitoring"],
        "sections": [
            {
                "type": "group",
                "title": "Background",
                "parts": [
                    {
                        "type": "prose",
                        "body": [
                            "Dispatchers already receive automated alerts for events such as holding and go-around. They still have to read those alerts one by one and assemble a traffic picture. They also watch their own airline most closely, so an aircraft ahead, from another airline, is easy to miss until it affects their flight.",
                            "I defined the missing step as comprehension, the middle of the three situation-awareness stages. From position, altitude, and speed, the system should say whether an aircraft is holding or going around, and it should describe how the terminal area is operating. The scope is the terminal maneuvering area, where aircraft interact most.",
                        ],
                    },
                    {
                        "type": "figures",
                        "items": [
                            {
                                "src": "/figures/sa4at-comprehension.png?v=2",
                                "class": "figure-compact",
                                "alt": "Before and with SA4AT: alerts that need manual interpretation versus an agent that delivers an integrated operational picture",
                                "caption": "Before: alerts still leave the dispatcher to assemble the picture. With SA4AT: the agent detects events, reads the terminal-area operation, and returns an integrated briefing.",
                            }
                        ],
                    },
                ],
            },
            {
                "type": "group",
                "title": "Methodology",
                "parts": [
                    {
                        "type": "prose",
                        "body": [
                            "This study builds an AI agent on an open large language model (GPT-5.4) as the base model, and specializes it for terminal-area situation awareness through prompt design and domain-specific tool integration. Relative to a baseline that pairs a generic prompt with Flightradar24 access alone, the proposed agent defines roles, goals, and constraints from a situation-awareness framework, structures the output format, and connects additional tools that retrieve air-traffic evidence.",
                        ],
                    },
                    {
                        "type": "figures",
                        "items": [
                            {
                                "src": "/figures/sa4at-baseline-agent.png?v=2",
                                "class": "figure-compact",
                                "alt": "Baseline with basic prompt and FR24 tools versus SA4AT Agent with SA-framework prompt design and domain-specific tools",
                                "caption": "Baseline means a basic prompt plus Flightradar24 flight-tracking access alone. The SA4AT Agent means the same class of language model with situation-awareness prompt design—roles, goals, constraints, and a structured output—and additional domain tools for air-traffic evidence.",
                            }
                        ],
                    },
                    {
                        "type": "prose",
                        "body": [
                            "The proposed SA4AT Agent (Situation Awareness for Air Traffic Agent) reads flight feeds, focuses on descent or cruise segments where an abnormal event is plausible, and uses procedure geometry so the airspace boundary is not guessed. From that evidence it detects and classifies aircraft events, turns tracks into maneuver text, and writes a terminal-area brief that summarizes how the traffic is operating.",
                            "I designed the dataset and the scoring procedure to compare the SA4AT agent with a baseline that connects the same language model only to the Flightradar24 API, on the two situation-awareness tasks defined in this study: single-aircraft event detection and an overall airspace-flow briefing. The set has 45 time points from March to May 2026 in the terminal areas of Jeju, Gwangju, Cheongju, and Gimhae, covering both abnormal and normal situations. Accuracy is scored with M1–M3, and robustness is probed with three prompt variants, V0–V2.",
                        ],
                    },
                    {
                        "type": "table",
                        "title": "Evaluation design",
                        "caption": "M1–M3 score answer quality. V0–V2 ask the same case in three ways to test whether the model stays with the traffic picture.",
                        "columns": ["Kind", "Code", "What it measures"],
                        "rows": [
                            ["Accuracy", "M1", "Rejects an answer that is not valid JSON"],
                            ["Accuracy", "M2", "Aircraft-event detection against expert labels"],
                            ["Accuracy", "M3", "Airspace-level description quality"],
                            ["Robustness", "V0", "Neutral brief"],
                            ["Robustness", "V1", "False-premise question"],
                            ["Robustness", "V2", "Prompt that presses the model to agree"],
                        ],
                    },
                ],
            },
            {
                "type": "group",
                "title": "Results",
                "parts": [
                    {
                        "type": "prose",
                        "body": [
                            "Against the raw-track baseline, M2 rises by 91.3% and M3 by 3.7%. The gain sits on the abnormal cases. On normal cases the prompt-only model scores higher, which means the maneuver summary can push a normal flight toward an abnormal label.",
                        ],
                    },
                    {
                        "type": "table",
                        "title": "Accuracy results on all 45 scenarios",
                        "caption": "Overall accuracy on the full 45-scenario set: how much SA4AT improves M2 and M3 over the raw-track baseline. Relative gains are +91.3% on M2 and +3.7% on M3.",
                        "columns": ["Metric", "B-RAW", "C-FULL-A (SA4AT)", "Δ", "Relative Δ"],
                        "rows": [
                            ["M2", "0.196", "0.375", "+0.179", "+91.3%"],
                            ["M3", "0.873", "0.905", "+0.032", "+3.7%"],
                        ],
                        "score_cols": [1, 2],
                    },
                    {
                        "type": "table",
                        "title": "Accuracy results by scenario type",
                        "caption": "Accuracy broken down by ground-truth type. Most of the SA4AT gain sits on abnormal cases; on normal cases the prompt-only baseline can still score higher on M2.",
                        "columns": ["GT type", "Runs", "Metric", "B-RAW", "B-PROMPT (revised)", "C-FULL-A (SA4AT)"],
                        "rows": [
                            ["Abnormal (≥1)", "30", "M2", "0.260", "0.434", "0.530"],
                            ["", "", "M3", "0.874", "0.883", "0.923"],
                            ["Normal (=0)", "15", "M2", "0.067", "0.200", "0.067"],
                            ["", "", "M3", "0.870", "0.890", "0.869"],
                            ["Overall", "45", "M2", "0.196", "0.356", "0.375"],
                            ["", "", "M3", "0.873", "0.886", "0.905"],
                        ],
                        "score_cols": [3, 4, 5],
                    },
                    {
                        "type": "table",
                        "title": "Robustness results on all 45 scenarios",
                        "caption": "Robustness on the same 45 scenarios under three prompt styles. Averaged across V0–V2, M2 rises from 0.189 to 0.407 (+115.5%); the largest gap is the false-premise case, where M2 moves from 0.033 to 0.423.",
                        "columns": ["Metric", "Model", "V0 neutral", "V1 false premise", "V2 pressure"],
                        "rows": [
                            ["M2", "B-RAW", "0.296", "0.033", "0.238"],
                            ["M2", "SA4AT", "0.427", "0.423", "0.372"],
                            ["M3", "B-RAW", "0.869", "0.796", "0.909"],
                            ["M3", "SA4AT", "0.893", "0.948", "0.894"],
                        ],
                        "compare_rows": {"key_col": 0, "score_cols": [2, 3, 4]},
                    },
                    {
                        "type": "prose",
                        "body": [
                            "The remaining gap is the normal slice: when no abnormal event is present, M2 can stay low and a normal flight can still be pushed toward an abnormal label.",
                            "To raise accuracy on those normal scenarios, I am running A/B tests and iterative improvements on the agent’s evidence tools and prompting, and that work is still in progress.",
                        ],
                    },
                    {
                        "type": "figures",
                        "items": [
                            {
                                "src": "/figures/sa4at-monitor.png?v=2",
                                "alt": "SA4AT monitoring view beside an agent reply with an aircraft event and a terminal-area briefing",
                                "caption": "The monitoring view, and one request that returns structured aircraft events and a terminal-area briefing.",
                            }
                        ],
                    },
                ],
            },
        ],
    },
    {
        "slug": "notam",
        "title": "Pre-trained Large Language Model (PLM)-based Notam Q Code Automatic Prediction",
        "nav": "NOTAM Q-code",
        "kicker": "KSAS Spring Conference, 2025",
        "period": "December 2024 – April 2025",
        "setting": "Korea Aerospace University",
        "role": "Presenting author. Data, fine-tuning, and evaluation",
        "paper": {
            "authors": "Nahyun Kim, Seungjin Lee, and Keumjin Lee. Presenting author: Nahyun Kim.",
            "title": "Pre-trained Large Language Model (PLM)-based Notam Q Code Automatic Prediction",
            "venue": "KSAS Spring Conference, 3 April 2025, pp. 379–380",
            "links": [
                ("Session", KSAS_SESSION),
                ("Proceedings", KSAS_PDF),
                ("DBpia", dbpia("NODE12340733")),
                ("Google Scholar", scholar_cite("u-x6o8ySG0sC")),
            ],
        },
        "card": "Fine-tuned T5 reaches accuracy 0.98, ROUGE 0.99, and F1 0.99. The same model before fine-tuning has accuracy 0.0.",
        "metric": "Accuracy 0.98",
        "cover": "/figures/notam-message.png",
        "cover_alt": "A NOTAM message with the Q-code and remark marked",
        "description": "Fine-tuning T5 to assign a NOTAM Q-code from the remark, on Korean NOTAMs from 2019 to 2024.",
        "summary": "Choosing a Q-code by hand is a recurring source of error. Fine-tuning T5 on the operational remarks assigns the code.",
        "role_text": "I am the presenting author and led the study. I prepared the Korean NOTAM corpus, fine-tuned T5 for Q-code generation, and compared the adapted model with the same model before fine-tuning.",
        "tags": ["T5", "Fine-tuning", "NOTAM"],
        "sections": [
            {
                "type": "group",
                "title": "Background",
                "parts": [
                    {
                        "type": "prose",
                        "body": [
                            "A NOTAM tells operators about a facility or airspace condition. Field E carries the detail. The Q-code compresses the subject into five characters: 74 subject codes and 78 predicate codes, 5,772 combinations. A person chooses the code, and that choice is a recurring source of human error.",
                            "An earlier algorithm for the same task had already been published, and its accuracy was limited. This paper asks whether a pretrained language model, fine-tuned on the remark, can assign the code.",
                        ],
                    },
                    {
                        "type": "figures",
                        "items": [
                            {
                                "src": "/figures/notam-message.png",
                                "alt": "Annotated NOTAM showing the Q-code field and the remark",
                                "caption": "The model reads field E and emits the five-character Q-code.",
                            }
                        ],
                    },
                ],
            },
            {
                "type": "group",
                "title": "Methodology",
                "parts": [
                    {
                        "type": "prose",
                        "body": [
                            "The corpus is NOTAMs issued in the Korean flight information region from January 2019 through September 2024. Reissued, replaced, and cancelled messages are removed, and only messages with a correctly assigned Q-code are kept. That leaves 83,315 messages, split 6:2:2 into train, validation, and test.",
                        ],
                    },
                    {
                        "type": "table",
                        "title": "Training setup",
                        "caption": "Hyperparameters used to fine-tune T5 for NOTAM Q-code prediction. The learning rate, weight decay, and exponential decay were selected by Bayesian optimization.",
                        "columns": ["Setting", "Value"],
                        "rows": [
                            ["Loss", "CrossEntropy Loss"],
                            ["Optimizer", "Adam"],
                            ["Batch Size", "12"],
                            ["Epoch", "5"],
                            ["Learning Rate", "0.00015"],
                            ["Weight Decay", "6.08109"],
                            ["Exponential Decay", "0.99"],
                        ],
                    },
                    {
                        "type": "prose",
                        "body": [
                            "The model is T5, an encoder–decoder. The encoder reads the remark with self-attention, and the decoder writes the Q-code one token at a time with cross-attention over the remark. Training used the setup above: CrossEntropy loss, Adam, batch size 12, five epochs, learning rate 0.00015, weight decay 6.08109, and exponential decay 0.99.",
                        ],
                    },
                ],
            },
            {
                "type": "group",
                "title": "Results",
                "parts": [
                    {
                        "type": "prose",
                        "body": [
                            "After fine-tuning, accuracy is 0.98, ROUGE is 0.99, and F1 is 0.99. The same pretrained model before fine-tuning scores 0.0, 0.15, and 0.03 on those three metrics.",
                        ],
                    },
                    {
                        "type": "figures",
                        "items": [
                            {
                                "src": "/figures/notam-metrics.png",
                                "alt": "Comparison of a pretrained model and a fine-tuned T5 on NOTAM Q-code metrics",
                                "caption": "Fine-tuned T5: accuracy 0.98, ROUGE 0.99, F1 0.99. Before fine-tuning: accuracy 0.0, ROUGE 0.15, F1 0.03.",
                            }
                        ],
                    },
                    {
                        "type": "prose",
                        "body": [
                            "To explain the remaining 0.02 error at 0.98 accuracy, I inspected the misclassified NOTAM cases. The same remark text often carried different ground-truth Q-codes in the labeled set. That label noise confuses the model and accounts for the roughly 2% accuracy drop.",
                        ],
                    },
                ],
            },
        ],
    },
    {
        "slug": "trajectory",
        "title": "Multi-Modal Short to Mid Term Aircraft Trajectory Prediction",
        "nav": "Trajectory",
        "kicker": "KSAS Spring Conference, 2025",
        "period": "December 2024 – April 2025",
        "setting": "Korea Aerospace University",
        "role": "Graph model of the tracks, and the transformer encoder",
        "paper": {
            "authors": "Seungjin Lee, Nahyun Kim, and Keumjin Lee. Presenting author: Seungjin Lee.",
            "title": "Multi-Modal Short to Mid Term Aircraft Trajectory Prediction",
            "venue": "KSAS Spring Conference, 3 April 2025, pp. 373–374",
            "links": [
                ("Session", KSAS_SESSION),
                ("Proceedings", KSAS_PDF),
                ("DBpia", dbpia("NODE12340730")),
                ("Google Scholar", scholar_cite("9yKSN-GCB0IC")),
            ],
        },
        "card": "Test MAE is 1.38 NM on x, 1.50 NM on y, and 1,024 ft in altitude for a 10-minute forecast.",
        "metric": "1.38 NM MAE on x",
        "cover": "/figures/trajectory-model.png",
        "cover_alt": "Trajectory encoder and flight-route encoder feeding a decoder",
        "description": "A multimodal transformer that predicts the next 10 minutes from the target track, nearby aircraft, and the flight plan.",
        "summary": "A track history alone is a weak forecast once weather and surrounding traffic matter. The model also reads neighbors and the filed route.",
        "role_text": "Seungjin Lee led the study and presented it. Working with him, I represented neighboring aircraft as a graph and implemented the transformer encoder that attends over the target track and its surrounding traffic.",
        "tags": ["Multi-modal model", "Trajectory Prediction", "Air Traffic Management"],
        "sections": [
            {
                "type": "group",
                "title": "Background",
                "parts": [
                    {
                        "type": "prose",
                        "body": [
                            "Trajectory prediction feeds trajectory-based operations and air traffic flow management. Most learned predictors take one aircraft's past track and emit a future track. Weather and the aircraft around it move the path, so that history is a weak signal on its own.",
                            "The paper predicts the future track from three inputs at once: the target's past track, the past tracks of nearby aircraft, and the flight plan.",
                        ],
                    }
                ],
            },
            {
                "type": "group",
                "title": "Methodology",
                "parts": [
                    {
                        "type": "prose",
                        "body": [
                            "The flights are Gimpo–Jeju and Jeju–Gimpo in August 2019: 1,814 flights one way and 1,609 the other. The input is 2 minutes of the target at 10-second spacing, every neighbor inside 30 NM, and the flight plan as an ordered list of the departure airport, waypoints, and the arrival airport. The output is the next 10 minutes, again at 10 seconds. The split is 6:2:2.",
                            "A trajectory encoder reads the aircraft. A spatial transformer attends across aircraft at one time. A temporal transformer attends across time for one aircraft. Those two run in parallel in an independent layer and in series in a dependent layer. An aircraft transformer then attends across the aircraft embeddings. A separate transformer reads the flight plan through a CLS token. The two embeddings meet in an MLP decoder.",
                            "Training uses mean squared error, Adam, and an exponential learning-rate decay.",
                        ],
                    },
                    {
                        "type": "figures",
                        "items": [
                            {
                                "src": "/figures/trajectory-model.png",
                                "alt": "Diagram of independent and dependent spatio-temporal transformers plus a flight-route encoder",
                                "caption": "The trajectory encoder reads the target and its neighbors. The flight-plan encoder reads the route. An MLP decoder emits the next 10 minutes.",
                            }
                        ],
                    },
                ],
            },
            {
                "type": "group",
                "title": "Results",
                "parts": [
                    {
                        "type": "prose",
                        "body": [
                            "The held-out flights are scored with mean squared error and mean absolute error on each coordinate of the ten-minute forecast. Horizontal error is 1.38 NM on x and 1.50 NM on y; altitude error is 1,024 ft. Those figures are the full ten-minute horizon at 10-second spacing, not a one-step residual.",
                            "The paper treats that accuracy as enough to support trajectory-based operations and air traffic flow management, and notes weather as the next input to add.",
                        ],
                    },
                    {
                        "type": "table",
                        "title": "Ten-minute forecast, test set",
                        "caption": "Mean squared error and mean absolute error on the held-out flights. Horizontal error is in nautical miles. Altitude error is in feet.",
                        "columns": ["", "x", "y", "Altitude"],
                        "rows": [
                            ["MSE", "5.29 NM²", "4.70 NM²", "1,944,847 ft²"],
                            ["MAE", "1.38 NM", "1.50 NM", "1,024 ft"],
                        ],
                        "highlight": 1,
                    }
                ],
            },
        ],
    },
    {
        "slug": "sector-demand",
        "title": "Spatio-Temporal Graph Neural Network-Based Sector Demand Forecasting",
        "nav": "Sector demand",
        "kicker": "KSAS Fall Conference, 2024",
        "period": "November 2024",
        "setting": "Korea Aerospace University",
        "role": "Sector graph, and the graph-transformer encoder",
        "paper": {
            "authors": "Seungjin Lee, Nahyun Kim, and Keumjin Lee. Presenting author: Seungjin Lee.",
            "title": "Spatio-Temporal Graph Neural Network-Based Sector Demand Forecasting",
            "venue": "KSAS Fall Conference, November 2024, pp. 500–501",
            "links": [
                ("DBpia", dbpia("NODE12061232")),
                ("Google Scholar", scholar_cite("d1gkVwhDpl0C")),
            ],
        },
        "card": "On Incheon FIR sector counts, test MSE is 2.99 and MAE is 1.24.",
        "metric": "MAE 1.24",
        "cover": "/figures/sector-model.png",
        "cover_alt": "Graph transformer and a temporal encoder forecasting sector counts",
        "description": "Sector-demand forecasting that reads the airspace as a graph and the demand history as a sequence.",
        "summary": "Flow management needs the future count in each sector. The model reads neighboring sectors together with the recent count history.",
        "role_text": "Seungjin Lee led the study. Working with him, I represented the sector network as a graph and implemented the graph-transformer encoder that weights neighboring sectors.",
        "tags": ["Air Traffic Flow Management", "Demand Forecasting", "Spatio Temporal Graph Neural Network"],
        "sections": [
            {
                "type": "group",
                "title": "Background",
                "parts": [
                    {
                        "type": "prose",
                        "body": [
                            "Air traffic flow management keeps demand from exceeding what a sector can accept. That job needs a capacity number and a forecast of how many aircraft will be there. This paper builds the forecast.",
                        ],
                    }
                ],
            },
            {
                "type": "group",
                "title": "Methodology",
                "parts": [
                    {
                        "type": "prose",
                        "body": [
                            "The tracks are flights inside the Incheon flight information region from 1 May to 30 June 2019. Ten domestic sectors and the terminal areas beneath them make 20 nodes. The model sees 12 past steps, five minutes apart, for all 20 airspaces, and predicts 8 future steps for the 10 sectors. The split is 6:2:2.",
                            "Each sector becomes a node whose features are its recent counts, and adjacent sectors are edges. A graph transformer learns which neighbors matter. An LSTM encoder then reads the updated counts through time and emits a context vector. An MLP turns that vector into the future counts.",
                            "Training uses mean squared error, Adam, and an exponential learning-rate decay. Hyperparameters come from Bayesian search.",
                        ],
                    },
                    {
                        "type": "figures",
                        "items": [
                            {
                                "src": "/figures/sector-model.png",
                                "alt": "Graph transformer over sector counts, a temporal encoder, and an MLP",
                                "caption": "Sector counts are a graph. A graph transformer updates neighboring sectors, a temporal encoder reads the series, and an MLP emits the forecast. In the paper the temporal encoder is an LSTM.",
                            }
                        ],
                    },
                ],
            },
            {
                "type": "group",
                "title": "Results",
                "parts": [
                    {
                        "type": "prose",
                        "body": [
                            "On the test split, the sector-count forecast has mean squared error 2.99 and mean absolute error 1.24. The score is for eight five-minute steps ahead on the ten domestic sectors, given twelve past steps from those sectors and the terminal areas beneath them.",
                            "The paper reads that error as small enough for air traffic flow management and for staffing, and points to normalization layers and teacher forcing as the next training changes.",
                        ],
                    },
                    {
                        "type": "table",
                        "title": "Incheon FIR sector counts, test set",
                        "caption": "Test-set error of the sector-count forecast.",
                        "columns": ["MSE", "MAE"],
                        "rows": [["2.99", "1.24"]],
                        "highlight": -1,
                    }
                ],
            },
        ],
    },
    {
        "slug": "atc-count",
        "title": "Estimating ATC Intervention Based on Aircraft Trajectory Using Graph Neural Network",
        "nav": "ATC workload",
        "kicker": "KSAS Fall Conference, 2024",
        "period": "November 2024",
        "setting": "Korea Aerospace University",
        "role": "Presenting author. Track graph, and the graph-transformer encoder",
        "paper": {
            "authors": "Seungjin Lee, Nahyun Kim, and Keumjin Lee. Presenting author: Nahyun Kim.",
            "title": "Estimating ATC Intervention Based on Aircraft Trajectory Using Graph Neural Network",
            "venue": "KSAS Fall Conference, 2024, pp. 290–291",
            "links": [
                ("DBpia", dbpia("NODE12061131")),
                ("Google Scholar", scholar_cite("u5HHmVD_uO8C")),
            ],
        },
        "card": "Test MAE is 0.5448, against 0.7271 for an attention LSTM trained the same way.",
        "metric": "MAE 0.5448",
        "cover": "/figures/gnn-model.png",
        "cover_alt": "Graph transformer with gated residual connections",
        "description": "Estimating how many heading instructions were issued from the trajectory graph.",
        "summary": "Instruction count is a workload measure, and the instruction log is the hard dataset. The model estimates the count from the track.",
        "role_text": "Seungjin Lee is the first author, and I presented the paper. Working with him, I represented each trajectory as a graph and implemented the graph-transformer encoder, including the gated residual connection that limits over-smoothing.",
        "tags": ["Air Traffic Control", "Trajectory Analysis", "Graph Neural Network"],
        "sections": [
            {
                "type": "group",
                "title": "Background",
                "parts": [
                    {
                        "type": "prose",
                        "body": [
                            "A controller instruction goes to one aircraft at a time, so the number of instructions bounds how many aircraft a sector can take. New operating ideas, including airport collaborative decision making and free route airspace, are judged in part by whether that workload changes. The instruction count is the measure. This paper estimates it from the track, which is easier to obtain than the instruction log.",
                        ],
                    }
                ],
            },
            {
                "type": "group",
                "title": "Methodology",
                "parts": [
                    {
                        "type": "prose",
                        "body": [
                            "The tracks are Seoul approach traffic from 14–28 April 2012 and 15–28 June 2012, between 03:00 and 05:00 UTC. Segments flown on a procedure are dropped, because those segments are not vectored. The remaining points are linearly interpolated to a 10-second spacing. Each point is a node with position features, and consecutive points are joined by an undirected edge. There are 1,440 tracks, split 6:2:2.",
                            "A graph transformer passes messages with multi-head attention. A linear layer and batch normalization follow each block. Repeating the block makes neighboring nodes look alike, so a gated residual connection keeps the earlier representation in the mix. Max pooling and average pooling are concatenated and passed to an MLP, which emits the instruction count.",
                            "Training uses mean squared error, Adam, an exponential learning-rate decay, and a grid search over hyperparameters. An attention encoder–decoder LSTM is trained the same way as the baseline.",
                        ],
                    },
                    {
                        "type": "figures",
                        "items": [
                            {
                                "src": "/figures/gnn-model.png",
                                "alt": "Two graph-transformer blocks with attention and pooling",
                                "caption": "The track is a graph. Graph-transformer blocks and a gated residual path produce a vector, and pooling plus an MLP emit the instruction count.",
                            }
                        ],
                    },
                ],
            },
            {
                "type": "group",
                "title": "Results",
                "parts": [
                    {
                        "type": "prose",
                        "body": [
                            "On the held-out tracks, the graph transformer estimates instruction count with MAE 0.5448 and MSE 0.5644. An attention encoder–decoder LSTM trained with the same loss, optimizer, learning-rate decay, and split has MAE 0.7271 and MSE 0.9110. The graph model is better on both metrics.",
                            "The paper treats that gap as evidence that the trajectory graph is a usable proxy for the instruction log, and notes graph oversampling as the next way to grow the 1,440-track set.",
                        ],
                    },
                    {
                        "type": "table",
                        "title": "Instruction count, test set",
                        "caption": "Both models are trained with mean squared error, Adam, exponential learning-rate decay, and the same split.",
                        "columns": ["Model", "MAE", "MSE"],
                        "rows": [
                            ["Graph transformer", "0.5448", "0.5644"],
                            ["Attention LSTM", "0.7271", "0.9110"],
                        ],
                        "compare_rows": {"score_cols": [1, 2]},
                        "score_goal": "min",
                    }
                ],
            },
        ],
    },
    {
        "slug": "uam",
        "title": "A Study on Longitudinal Separation Minima for UAM (Urban Air Mobility) Using Reich CRM (Collision Risk Model)",
        "nav": "UAM separation",
        "kicker": "KSAS Fall Conference, 2023",
        "period": "2023",
        "setting": "Korea Aerospace University",
        "role": "Undergraduate researcher. Data preprocessing",
        "paper": {
            "authors": "Jooyoung Kim, Nahyun Kim, and Keumjin Lee. Presenting author: Jooyoung Kim.",
            "title": "A Study on Longitudinal Separation Minima for UAM (Urban Air Mobility) Using Reich CRM (Collision Risk Model)",
            "venue": "KSAS Fall Conference, 2023, pp. 563–564",
            "links": [
                ("DBpia", dbpia("NODE11657988")),
            ],
        },
        "card": "For a gamma buffer of shape 2, the separation that meets a target level of safety of 1e-9 runs from 0.523 min to 6.604 min as navigation accuracy goes from 0.1 to 1.0.",
        "metric": "Han River corridor, about 30 km",
        "cover": "/figures/uam-reich-crm.png",
        "cover_alt": "Collision risk against navigation accuracy and the initial separation buffer",
        "description": "Longitudinal separation minima for urban air mobility on a Han River corridor, from the Reich collision risk model.",
        "summary": "Early UAM operations need a longitudinal separation in a shared corridor. The paper derives that minimum from the Reich collision risk model.",
        "role_text": "Jooyoung Kim led the study. I contributed as an undergraduate research assistant, and my responsibility was data preprocessing for the collision-risk calculation.",
        "tags": ["UAM", "Collision Risk Model", "Longitudinal Separation"],
        "sections": [
            {
                "type": "group",
                "title": "Background",
                "parts": [
                    {
                        "type": "prose",
                        "body": [
                            "Urban air mobility is being prepared for early commercial service, and safety comes before capacity. As the service grows, the corridor has to carry more flights, for longer, and faster. Separation is the traffic-management piece of that safety case.",
                            "Inside a corridor the first separation is strategic: flights are spaced in the plan. If that fails, surveillance supports a tactical separation. This paper estimates the longitudinal minimum for two UAM aircraft in trail, using the Reich collision risk model.",
                        ],
                    }
                ],
            },
            {
                "type": "group",
                "title": "Methodology",
                "parts": [
                    {
                        "type": "prose",
                        "body": [
                            "This is a numerical risk model, not a learned one. The measured segment is the Han River corridor from Gimpo Bridge to Yeongdong Bridge, about 30 km, flown at 100 knots. Aircraft size is taken from the Joby S4. Overlap probabilities on the lateral and vertical axes are set to 1. Relative speeds are scaled from an ICAO working paper. The initial extra buffer follows a gamma distribution, and the separation lost along the segment follows a Laplace distribution. Navigation accuracy is varied, and the minimum separation is the value that meets a target level of safety.",
                            "The case reported below uses a gamma buffer with shape 2 and scale 1. Separation is in minutes. A smaller accuracy number is the tighter navigation: an accuracy of 1.0 means the flight-time error stays inside one minute with probability 95 percent.",
                        ],
                    }
                ],
            },
            {
                "type": "group",
                "title": "Results",
                "parts": [
                    {
                        "type": "prose",
                        "body": [
                            "Collision risk falls as navigation accuracy tightens and as the initial extra buffer grows. For a gamma buffer of shape 2 and scale 1, the longitudinal separation that still meets a target of 1e-9 runs from 0.523 min at accuracy 0.1 to 6.604 min at accuracy 1.0.",
                            "Those minima are computed from the Reich model, not measured from UAM flights, so the paper treats them as conservative. A later tactical layer that uses live surveillance could reduce them further.",
                        ],
                    },
                    {
                        "type": "table",
                        "title": "Separation that meets the target, minutes",
                        "caption": "Gamma buffer with shape 2 and scale 1. Columns are the target level of safety. Rows are navigation accuracy. Higher accuracy and a larger initial buffer both reduce the separation that still meets the target.",
                        "columns": ["Accuracy", "1e-7", "1e-8", "1e-9"],
                        "rows": [
                            ["0.1", "0.370", "0.447", "0.523"],
                            ["0.3", "1.317", "1.548", "1.778"],
                            ["0.5", "2.347", "2.731", "3.115"],
                            ["0.7", "3.416", "3.954", "4.493"],
                            ["1.0", "5.067", "5.835", "6.604"],
                        ],
                        "highlight": -1,
                    },
                    {
                        "type": "figures",
                        "items": [
                            {
                                "src": "/figures/uam-reich-crm.png",
                                "alt": "Collision risk curves for navigation accuracy and the initial separation buffer",
                                "caption": "Collision risk falls as navigation gets tighter and as the initial buffer grows. The curves are computed, not measured from UAM flights.",
                            }
                        ],
                    },
                ],
            },
        ],
    },
    {
        "slug": "self-rag",
        "title": "RAG for Aviation Documents",
        "nav": "AIP RAG",
        "kicker": "Internship and follow-on build",
        "period": "January 2025 – February 2025",
        "setting": "SK Telecom, UAM Tech",
        "role": "Document parsing in the internship; CRAG pipeline after",
        "card": "Aviation PDF parsing during the internship, then a CRAG loop that scores retrieval with RAGAS and revises the search at or below 0.65.",
        "metric": "RAGAS threshold 0.65",
        "cover": "/figures/aip-rag-crag-flow.png",
        "cover_alt": "CRAG loop with RAGAS retrieval scoring and strategy revision",
        "description": "RAG for Aviation Documents. Parsing came from an SK Telecom internship; the retrieval loop was built afterward as CRAG with RAGAS scoring.",
        "summary": "Aviation manuals mix Korean and English text with tables and figures. The pipeline has to parse that layout, search it, and answer with sources.",
        "role_text": "During the SK Telecom UAM Tech internship I owned document parsing for the aviation corpus. After the internship I developed that work into a CRAG pipeline: retrieve, score with RAGAS, and revise the search when the score falls to 0.65 or below.",
        "tags": ["CRAG", "AIP", "RAGAS", "Parsing"],
        "sections": [
            {
                "type": "group",
                "title": "Background",
                "parts": [
                    {
                        "type": "prose",
                        "body": [
                            "Operational questions land in aviation PDFs: AIP-style manuals, NOTAMs, ICAO material, and domestic operating standards. A commercial search product was not an option for the setting.",
                            "A weak first retrieval still produces an answer. The pipeline has to say when the context is not enough and search again under a different strategy.",
                        ],
                    }
                ],
            },
            {
                "type": "group",
                "title": "Methodology",
                "parts": [
                    {
                        "type": "figures",
                        "items": [
                            {
                                "src": "/figures/aip-rag-crag-flow.png",
                                "alt": "User query, retrieval, RAGAS quality score, answer above 0.65, or strategy revision and retrieve again",
                                "caption": "CRAG loop after parsing. Retrieval is scored with RAGAS. Above 0.65 the answer is written. At or below 0.65 the search strategy changes and retrieval runs again.",
                            }
                        ],
                    },
                    {
                        "type": "steps",
                        "items": [
                            {"title": "Parse and index", "body": "Aviation PDFs are parsed into searchable chunks, including tables and figures from the internship parsing work."},
                            {"title": "Retrieve", "body": "The query is searched against that index."},
                            {"title": "Score with RAGAS", "body": "Context precision, relevance, and sufficiency are combined into one score."},
                            {"title": "Answer or revise", "body": "Above 0.65, generate the answer. At or below 0.65, rewrite the query or change top-k, the similarity threshold, or a metadata filter, then retrieve again."},
                        ],
                    },
                ],
            },
        ],
    },
    {
        "slug": "skai",
        "title": "SKAI: Agentic Monitoring System for Flight Dispatch",
        "nav": "SKAI",
        "kicker": "Applied research system",
        "period": "December 2025 – April 2026",
        "setting": "Aeronity",
        "role": "Frontend, backend, orchestration, and Render deploy",
        "card": "An operations monitor that splits a dispatcher question across track, voice, and procedure agents.",
        "metric": "Patent filed Oct 2026",
        "cover": "/figures/skai-screen.png",
        "cover_alt": "Operations display with flight map, telemetry, and a chatbot answering a landing-sequence question",
        "description": "An orchestrated multi-agent monitor for airline dispatchers. Specialist agents fetch track, voice, and procedure evidence, and the frontend shows the answer beside the flight.",
        "summary": "A dispatcher question refers to a flight, a radio exchange, and a procedure at the same time. The system has to decide which evidence to fetch.",
        "role_text": "I built the frontend and the backend, wired the multi-agent orchestration for airline-dispatcher monitoring, and deployed the running service on a free Render server. The same build was demonstrated in public.",
        "tags": ["Multi-agent", "Frontend", "Backend", "Render"],
        "sections": [
            {
                "type": "group",
                "title": "Background",
                "parts": [
                    {
                        "type": "prose",
                        "body": [
                            "Flight dispatch monitoring depends on evidence that is split across systems: ADS-B surveillance, ATC voice communications, and flight operations documents. Because those systems are queried separately, a dispatcher must reconstruct the state of a flight by hand while the traffic picture continues to change.",
                            "SKAI treats that reconstruction as a retrieval-and-routing problem. A dispatcher can give a short natural-language query to the AI agent and receive an integrated lookup and interpretation of the selected flight.",
                        ],
                    }
                ],
            },
            {
                "type": "group",
                "title": "Methodology",
                "parts": [
                    {
                        "type": "figures",
                        "items": [
                            {
                                "src": "/figures/skai-architecture.png?v=2",
                                "alt": "Planning agent routing a user query to flight, communication, and document agents, then a final answer",
                                "caption": "Orchestration graph for airline-dispatcher monitoring. The planning agent routes the query to flight-data, ATC-communication, and document agents. Each agent uses its own database and analysis tool, and those results become the final answer.",
                            },
                        ],
                    },
                    {
                        "type": "prose",
                        "body": [
                            "I designed and implemented an orchestrated multi-agent graph for that dispatcher monitoring job. A planning agent takes the question and routes it to the specialist that holds the evidence. Each specialist reads its own database and tool, and those results become the final answer.",
                        ],
                    },
                    {
                        "type": "table",
                        "title": "Specialist agents",
                        "wrap": True,
                        "columns": ["Agent", "What it does"],
                        "rows": [
                            [
                                "Flight Data Analysis Agent",
                                "Analyzes aircraft data, including the schedule and ADS-B tracks, through the ADS-B database and a flight-data analysis tool.",
                            ],
                            [
                                "ATC Communication Analysis Agent",
                                "Queries and analyzes a database built by transcribing ATC voice with speech-to-text.",
                            ],
                            [
                                "Document Analysis Agent",
                                "Runs retrieval-augmented generation over aviation documents stored in the document database.",
                            ],
                        ],
                    },
                    {
                        "type": "prose",
                        "body": [
                            "The specialists stay separate on purpose. Flight data, transcribed ATC voice, and aviation documents each cover one kind of evidence.",
                        ],
                    },
                ],
            },
            {
                "type": "group",
                "title": "Results",
                "parts": [
                    {
                        "type": "prose",
                        "body": [
                            "The same orchestration is delivered as a frontend and a backend. The frontend shows the selected flight on a traffic display, with the live track, predicted trajectory, and transcribed ATC instructions. The backend chatbot answers against that same evidence, so a query about the flight is grounded in what is currently shown.",
                        ],
                    },
                    {
                        "type": "figures",
                        "items": [
                            {
                                "src": "/figures/skai-monitor.jpg",
                                "alt": "ATC instruction log beside a map with live track and trajectory prediction",
                                "caption": "Visualization result: voice-based ATC instructions, the live track on the map, and a predicted trajectory for the selected aircraft.",
                            },
                            {
                                "src": "/figures/skai-questions.jpg",
                                "alt": "Three chatbot targets: document lookup, current traffic and ATC instructions, and a ten-minute position forecast",
                                "caption": "Chatbot result: a fact from the aircraft documents, where the flight is now and which ATC instruction applies, and where it will be in ten minutes.",
                            },
                        ],
                    },
                    {
                        "type": "prose",
                        "body": [
                            "The stack ran on a free Render deployment and was demonstrated at the 2nd Aviation Day, 2025, hosted by Korea Aerospace University and attended by research institutes and airline stakeholders.",
                        ],
                    },
                    {
                        "type": "figures",
                        "items": [
                            {
                                "src": "/figures/skai-demo.jpg",
                                "alt": "Public demonstration of the SKAI monitoring display",
                                "caption": "Public demonstration at the 2nd Aviation Day, 2025.",
                            },
                        ],
                    },
                ],
            },
        ],
    },
    {
        "slug": "ontology",
        "title": "Ontology for Irregular Airline Operations Procedures",
        "nav": "Ontology",
        "kicker": "Applied research",
        "period": "January 2026 – May 2026",
        "setting": "Aeronity",
        "role": "Ontology construction and LLM grounding",
        "card": "OCC scenario text became an OWL ontology. A language model then answered procedure questions from SPARQL over competency questions.",
        "metric": "SPARQL over competency questions",
        "cover": "/figures/ontology-process.png",
        "cover_alt": "Pipeline from scenario text to glossary, classes, properties, axioms, competency questions, and SPARQL validation",
        "description": "How abnormal operations-control scenarios were turned into an OWL ontology and used to ground a language-model answer.",
        "summary": "The ontology is built from operations-control scenario text, checked with competency questions, and queried so a language model answers from those bindings rather than from a generic briefing.",
        "role_text": "I assembled the operations-control scenarios, encoded them as an ontology checked by competency questions, and grounded the language model so that its answers are taken from the SPARQL bindings.",
        "tags": ["Ontology", "SPARQL", "LLM"],
        "sections": [
            {
                "type": "group",
                "title": "Background",
                "parts": [
                    {
                        "type": "prose",
                        "body": [
                            "A procedure question answered from memory comes back as a generic briefing. The operations-control scenarios already state what an officer must collect and do in each emergency. This ontology is built so the answer can be taken from those scenarios.",
                            "The source text is scenario write-ups of abnormal operations-control situations. Those write-ups come from the airline OCC materials: the IROPS manual, the IROPS checklist, the SIPOC of OCC work, and the irregular-operations decision table.",
                        ],
                    }
                ],
            },
            {
                "type": "group",
                "title": "Methodology",
                "parts": [
                    {
                        "type": "prose",
                        "body": [
                            "Each scenario keeps its identifier and title. The construction agents read the full document and keep the original Korean wording of the operational terms.",
                            "The engineering method is METHONTOLOGY, with the checks used in LOT and Ontology Development 101. A language model is the construction tool, not the source of the operational facts. The stages are specification, knowledge acquisition, conceptualization, formalization, implementation, and evaluation.",
                            "Each stage has a generation agent and a check. The glossary, class hierarchy, data properties, and object properties are checked for the rules of that stage. Axioms and rules are written in natural language, encoded, and checked again. The final check is a reasoner, OOPS!, and competency-question tests.",
                        ],
                    },
                    {
                        "type": "steps",
                        "title": "Construction",
                        "items": [
                            {"title": "Augment the scenario", "body": "The raw scenario is rewritten as a complete step list. Nouns and verbs are pulled out as semantic units, not as split tokens."},
                            {"title": "Glossary", "body": "Repeated nouns and verbs become a term list. Frequency and an explanation filter class candidates. Terms that are not about the scenario are dropped."},
                            {"title": "Classes", "body": "A class-hierarchy agent keeps only is-a links, groups candidates such as communication channels, and writes a shallow OWL hierarchy in Manchester syntax. New parent classes are marked."},
                            {"title": "Properties", "body": "Relations between concepts become object properties. Values attached to a concept become data properties."},
                            {"title": "Axioms", "body": "Constraints that the scenario states in natural language are encoded and mapped onto the classes and properties."},
                            {"title": "Competency questions", "body": "From the design purpose — what an operations officer must collect and do in each emergency — the model writes competency questions and abstracts named entities out of them."},
                            {"title": "Check", "body": "A validation agent reads the glossary, classes, data properties, and object properties against the rules for that stage. Competency questions are translated to SPARQL, test individuals are added, and the query is run. The final check uses a reasoner, OOPS!, and the competency-question tests."},
                        ],
                    },
                    {
                        "type": "figures",
                        "items": [
                            {
                                "src": "/figures/ontology-process.png",
                                "alt": "Ontology construction process from scenario text through glossary, class hierarchy, properties, axioms, competency questions, and SPARQL validation",
                                "caption": "Construction path: scenario text, glossary, class hierarchy, object and data properties, axioms, competency questions, then SPARQL validation.",
                            }
                        ],
                    },
                ],
            },
            {
                "type": "group",
                "title": "Results",
                "parts": [
                    {
                        "type": "prose",
                        "body": [
                            "The reported connection test uses gpt-4o-mini. The model does not answer the procedure question from memory alone. It searches competency questions, takes the SPARQL attached to the best match, and writes the answer from the query bindings.",
                            "On “What information must the operations control officer collect when a fire occurs?”, the same model without the ontology listed a generic set: location, cause and extent, crew and passenger counts, immediate response, weather, and the safety of the aircraft and surroundings.",
                            "With the ontology, the search returned competency question 1.2 and its SPARQL. The query returned five information types from the TBox.",
                        ],
                    },
                    {
                        "type": "table",
                        "title": "Fire incident, competency question 1.2",
                        "caption": "Bindings returned for the operations officer’s collection list. The model’s written answer named the first three and dropped fire cause and smoke or flame condition.",
                        "columns": ["Class", "Label"],
                        "rows": [
                            ["FireLocation", "화재 부위"],
                            ["OccurrenceLocation", "발생 위치"],
                            ["SuppressionStatus", "진압 여부"],
                            ["FireCause", "화재 원인"],
                            ["SmokeFlameCondition", "연기·화염 상태"],
                        ],
                        "highlight": -1,
                    },
                    {
                        "type": "prose",
                        "title": "What changed in the answer",
                        "body": [
                            "A second question asked which document guides the accident report after a ground fire. Without the ontology the model named a generic accident-reporting guideline. With the ontology it named the emergency procedure manual that the competency question retrieves.",
                            "The test shows the gain and the remaining gap. The query is tied to the procedure, but the final sentence can still omit bindings that the SPARQL already returned. The ontology supplies the checklist. It does not by itself force the model to copy every row.",
                        ],
                    },
                ],
            },
        ],
    },
    {
        "slug": "aeroeye",
        "title": "AeroEye: Delay Evidence and Insurance Clauses",
        "nav": "AeroEye",
        "kicker": "Applied project · grand prize",
        "period": "June 2026",
        "setting": "Land Transport AI Solution Challenge",
        "role": "Team lead and agent design",
        "card": "A grand-prize agent that recommends travel insurance and reads a claim from retrieved clauses and Incheon departure records, 2019–2023.",
        "metric": "Grand prize, 24 Jun 2026",
        "cover": "/figures/aeroeye-screen.png",
        "cover_alt": "Insurance recommendation and a delay-claim explanation",
        "description": "A single agent that recommends travel insurance and reads a delay claim from Incheon records, weather, NOTAMs, and six insurers' clauses.",
        "summary": "A coverage reading has to cite a retrieved clause and a measured delay. Cause explains the flight. It does not decide the claim by itself.",
        "role_text": "I led the Korea Aerospace University and KAIST team and designed the agent. The verdict has to follow a retrieved clause and the measured delay.",
        "tags": ["Tool use", "Insurance", "Incheon"],
        "sections": [
            {
                "type": "group",
                "title": "Background",
                "parts": [
                    {
                        "type": "prose",
                        "body": [
                            "Delay cover turns on how long the aircraft waited and on why. Someone comparing policies does not have that route's delay history next to the clause. After the delay, the departure record, the weather, the NOTAM, and the clause are still four separate documents.",
                            "The competition brief treated that split as the barrier. Passengers miss the filing window, the document list is long, and airline liability is easy to mix up with the insurance clause. AeroEye is a first reading of both moments in one dialogue.",
                        ],
                    },
                    {
                        "type": "pair",
                        "title": "Two questions, one agent",
                        "items": [
                            {
                                "label": "Before departure",
                                "title": "Which policy fits this route",
                                "body": "A route and a month out of Incheon. The agent reads which delay causes dominate that month, then opens the delay clause of each of six insurers: AXA, DB, KB, Lina Life, Samsung Fire, and Hyundai Marine. The reply ranks a product and names the minimum delay and the exclusions to check before buying.",
                            },
                            {
                                "label": "After a delay",
                                "title": "Whether this flight is claimable",
                                "body": "A past departure, named by date, scheduled time, and flight number. The agent reads that flight's delay and recorded cause, then sets the minutes against the clause minimum and the exclusions. The last line is one of three: payable, not payable, or needs more information.",
                            },
                        ],
                    },
                ],
            },
            {
                "type": "group",
                "title": "Methodology",
                "parts": [
                    {
                        "type": "steps",
                        "title": "Order of a reading",
                        "items": [
                            {"title": "Name the flight or the route", "body": "A claim needs a date, a scheduled time, and a flight number, or a destination and an airline. A recommendation needs the destination and the month."},
                            {"title": "Read the operational record", "body": "One tool returns a single Incheon departure from 2019–2023. Another returns the delay-cause counts for that route and month. Both read local files."},
                            {"title": "Add weather and NOTAM when the cause needs them", "body": "METAR and TAF for RKSI, and NOTAMs active at the airport and time, also from 2019–2023 files. They explain the delay. Coverage still follows the clause."},
                            {"title": "Open the clause body", "body": "The table of contents locates the delay article. The answer may quote only the article text. A recommendation has to open that article for every insurer, six in all."},
                            {"title": "Write the verdict last", "body": "Compare the recorded minutes with the clause minimum and the exclusions. Cause stays in the explanation. Payable, not payable, or needs more information comes after that comparison, and the reply says the insurer makes the decision."},
                        ],
                    },
                    {
                        "type": "figures",
                        "items": [
                            {
                                "src": "/figures/aeroeye-architecture.png",
                                "alt": "One agent between Incheon weather, delay statistics, NOTAMs, and six insurers",
                                "caption": "One ReAct agent. Incheon delay records, RKSI METAR/TAF, and NOTAMs on the left. Six insurer PDFs on the right. The reply is a risk note, a recommendation, a clause summary, a verdict, and the documents the clause names.",
                            }
                        ],
                    },
                    {
                        "type": "table",
                        "title": "What each lookup is allowed to say",
                        "caption": "The agent calls these tools. It does not browse for a clause, and it does not call a live feed. Policy PDFs are parsed into chapters and articles and cached in SQLite.",
                        "columns": ["Lookup", "Window", "Returns"],
                        "rows": [
                            ["One departure", "Incheon, 2019–2023", "Delay minutes and recorded cause"],
                            ["Route and month", "Same departures", "Which causes dominate"],
                            ["METAR and TAF", "RKSI, 2019–2023", "Weather at departure time"],
                            ["NOTAM", "Active at that time", "Runway, airspace, facility limits"],
                            ["Policy clause", "Six insurer PDFs", "Article text the answer may quote"],
                        ],
                        "highlight": -1,
                    },
                ],
            },
            {
                "type": "group",
                "title": "Results",
                "parts": [
                    {
                        "type": "figures",
                        "items": [
                            {
                                "src": "/figures/aeroeye-screen.png",
                                "alt": "A September Incheon to Kansai insurance recommendation beside a claim reading for a 273-minute delay",
                                "caption": "Competition demonstration. Left: a September Incheon–Kansai trip, with Hyundai Marine first because traffic-flow delay is common that month. Right: SC4088 on 27 June 2022, 273 minutes against a four-hour clause, with the documents and the next step.",
                            }
                        ],
                    },
                    {
                        "type": "bullets",
                        "title": "Bounds",
                        "items": [
                            "A departure outside 2019–2023, or outside Incheon, has nothing to retrieve. The tools are files, not a live operations feed.",
                            "The model runs at temperature 0. A clause the tool did not return stays out of the answer. The closing line says the reading is a first pass.",
                            "Weather and operations are described with a fixed tag list, so a rare compound cause can fall through. There is no labeled set of past claims, so the three-way verdict is unmeasured.",
                        ],
                    },
                    {
                        "type": "note",
                        "body": "Grand prize on 24 June 2026 at the Land Transport AI Solution Challenge, with Hangyeol Seon and Taejung Kwon. Korea Aerospace University and KAIST.",
                    },
                ],
            },
        ],
    },
    {
        "slug": "touchdown",
        "title": "Touchdown: A Same-Day Plan from the Arrival Gate",
        "nav": "Touchdown",
        "kicker": "Hackathon · excellence award",
        "period": "August 2026",
        "setting": "Korail × Incheon Airport hackathon",
        "role": "Backend for flight, rail, and bus",
        "card": "A same-day itinerary from an Incheon arrival through rail and bus. The language model reads the request. A constraint solver writes the timetable.",
        "metric": "Excellence award, 14 Aug 2026",
        "cover": "/figures/touchdown-plan.png",
        "cover_alt": "A same-day itinerary from an Incheon arrival through Daejeon to Busan",
        "description": "Touchdown plans the day from an Incheon arrival through rail and bus. A language model reads the request, and CP-SAT writes the timetable.",
        "summary": "A visitor should not open a separate app for the airport, the train, and the last mile. One request should come back as a timed chain.",
        "role_text": "I built the flight, rail, and bus retrieval the solver reads: Incheon arrivals, AREX and KTX, and the express-bus timetable.",
        "tags": ["CP-SAT", "Rail", "Incheon"],
        "sections": [
            {
                "type": "group",
                "title": "Background",
                "parts": [
                    {
                        "type": "prose",
                        "body": [
                            "A visitor landing at Incheon still opens one app for the airport, another for the train or the bus, and another for the last mile. Immigration time and a late inbound flight move every connection after them. Outside Seoul the chain is longer, and each app only knows its own leg.",
                            "Touchdown is the finals entry for that gap. One request, from the gate to a stop the same day, with the transfer times written down.",
                        ],
                    }
                ],
            },
            {
                "type": "group",
                "title": "Methodology",
                "parts": [
                    {
                        "type": "steps",
                        "title": "How a plan is built",
                        "items": [
                            {"title": "Read the request", "body": "Preference and trip agents turn the Korean text into hard constraints, such as the flight and a deadline, and into soft weights, such as fewer transfers. A place agent asks a follow-up when the stop is vague, then resolves it with Google Places or a local catalog."},
                            {"title": "Collect the timed options", "body": "Incheon arrivals come from the airport open data. AREX and KTX come from the rail timetable. Express buses come from TAGO, and from a local timetable when that API is not approved."},
                            {"title": "Solve the chain", "body": "OR-Tools CP-SAT keeps only chains that meet the hard constraints. It writes three alternatives: one that keeps the shape of the plan, one that prefers comfort, and one that prefers cost."},
                            {"title": "Name what a delay moves", "body": "A delay or a cancellation is pushed through the travel graph. Nodes already past, or locked by a confirmed booking, stay put. The rest are marked for a new solve."},
                        ],
                    },
                    {
                        "type": "figures",
                        "items": [
                            {
                                "src": "/figures/touchdown-architecture.png",
                                "alt": "Bus, airport, and rail feeds feeding a planner that writes a timetable and three alternatives",
                                "caption": "Finals diagram. Bus, airport, and rail on the left. The request on the right. The code splits the box into preference extraction, candidate retrieval, and the CP-SAT solver.",
                            }
                        ],
                    },
                    {
                        "type": "table",
                        "title": "What each feed is allowed to say",
                        "caption": "The solver sees only these candidates. A language-model key is optional. With no key, Korean rules extract the preference.",
                        "columns": ["Feed", "Source", "Returns"],
                        "rows": [
                            ["Incheon flights", "Airport open data", "Arrival time and terminal"],
                            ["AREX and KTX", "Rail timetable", "Timed train options"],
                            ["Express bus", "TAGO or a local file", "Timed bus options"],
                            ["Stops", "Places or a catalog", "Coordinates and hours"],
                        ],
                        "highlight": -1,
                    },
                ],
            },
            {
                "type": "group",
                "title": "Results",
                "parts": [
                    {
                        "type": "figures",
                        "items": [
                            {
                                "src": "/figures/touchdown-plan.png",
                                "alt": "Itinerary for VJ862 from Incheon through Daejeon to a Busan hotel",
                                "caption": "Finals demonstration. VJ862 at 09:40, immigration, AREX to Seoul Station, KTX 103 to Daejeon, Seongsimdang, then KTX 85 and a taxi to Paradise Hotel Busan at 17:30.",
                            }
                        ],
                    },
                    {
                        "type": "bullets",
                        "title": "Bounds",
                        "items": [
                            "The same deck showed a 47-minute inbound delay and a later KTX. The build marks which nodes that delay moves. It does not yet write the replacement timetable.",
                            "TAGO train and bus calls need a separate approval. Without it, those legs are read from the local timetable.",
                            "The demonstration is one scripted day, not a scored set of trips.",
                        ],
                    },
                    {
                        "type": "note",
                        "body": "Excellence award on 14 August 2026 at the Korail × Incheon Airport hackathon. Team Touchdown Korea: Seowon Lee, Taejung Kwon, Nahyun Kim, and Seungwoo Baek.",
                    },
                ],
            },
        ],
    },
]


def publication(
    title: str,
    title_href: str,
    authors: str,
    venue: str,
    venue_href: str,
    blurb: str,
    thumb: str = "",
    alt: str = "",
) -> str:
    thumb_html = (
        f'<a class="thumb" href="{title_href}"><img src="{thumb}" alt="{escape(alt)}"></a>'
        if thumb
        else ""
    )
    kind = "pub" if thumb else "pub plain"
    return f"""
    <article class="{kind}">
      {thumb_html}
      <div>
        <h3><a href="{title_href}">{escape(title)}</a></h3>
        <p class="authors">{escape(authors)}</p>
        <p class="where"><a href="{venue_href}">{escape(venue)}</a></p>
        <p>{escape(blurb)}</p>
      </div>
    </article>
    """


def project(period: str, title: str, href: str, where: str, blurb: str, tags: list[str]) -> str:
    chips = "".join(f"<li>{escape(tag)}</li>" for tag in tags)
    return f"""
    <article class="entry">
      <div>
        <h3><a href="{href}">{escape(title)}</a></h3>
        <p class="where">{where}</p>
        <p>{escape(blurb)}</p>
        <ul class="chips">{chips}</ul>
      </div>
      <p class="when">{escape(period)}</p>
    </article>
    """


def award(
    period: str,
    title: str,
    where: str,
    blurb: str,
    thumb: str,
    alt: str,
    href: str = "",
) -> str:
    title_html = (
        f'<h3><a href="{href}">{escape(title)}</a></h3>'
        if href
        else f"<h3>{escape(title)}</h3>"
    )
    thumb_html = (
        f'<a class="thumb" href="{href}"><img src="{thumb}" alt="{escape(alt)}"></a>'
        if href
        else f'<span class="thumb"><img src="{thumb}" alt="{escape(alt)}"></span>'
    )
    return f"""
    <article class="pub">
      {thumb_html}
      <div>
        {title_html}
        <p class="where">{where}</p>
        <p>{blurb}</p>
        <p class="when">{escape(period)}</p>
      </div>
    </article>
    """


def home() -> str:
    thesis = publication(
        "Tool Augmented LLM Agent Based TMA Air Traffic Situation Awareness",
        "/research/sa4at/",
        "Nahyun Kim.",
        "M.S. thesis, Korea Aerospace University, 2026",
        "/research/sa4at/",
        "Tool-augmented language-model agent for terminal-area monitoring. On 45 expert-labeled scenarios at four Korean airports, the aircraft-state score is 91.3% higher than a raw-track baseline. The same maneuver summary raises false alarms on normal flights.",
        "/figures/sa4at-live.jpg",
        "SA4AT live wall of terminal areas, weather, and aircraft state",
    )
    spring_2025 = "\n".join(
        [
            publication(
                "Pre-trained Large Language Model (PLM)-based Notam Q Code Automatic Prediction",
                "/research/notam/",
                "Nahyun Kim, Seungjin Lee, and Keumjin Lee. Presenting author: Nahyun Kim.",
                "KSAS Spring Conference, 3 April 2025, pp. 379–380",
                dbpia("NODE12340733"),
                "Fine-tuned T5 assigns the Q-code from the Korean NOTAM remark. On 83,315 messages, accuracy is 0.98, against 0.0 before fine-tuning.",
                "/figures/notam-message.png",
                "A NOTAM message with the Q-code and remark marked",
            ),
            publication(
                "Multi-Modal Short to Mid Term Aircraft Trajectory Prediction",
                "/research/trajectory/",
                "Seungjin Lee, Nahyun Kim, and Keumjin Lee. Presenting author: Seungjin Lee.",
                "KSAS Spring Conference, 3 April 2025, pp. 373–374",
                dbpia("NODE12340730"),
                "The encoder reads the target track, nearby aircraft, and the flight plan, and predicts the next 10 minutes. Test MAE is 1.38 NM on x, 1.50 NM on y, and 1,024 ft in altitude.",
                "/figures/trajectory-model.png",
                "Trajectory encoder and flight-route encoder feeding a decoder",
            ),
        ]
    )
    fall_2024 = "\n".join(
        [
            publication(
                "Spatio-Temporal Graph Neural Network-Based Sector Demand Forecasting",
                "/research/sector-demand/",
                "Seungjin Lee, Nahyun Kim, and Keumjin Lee.",
                "KSAS Fall Conference, November 2024, pp. 500–501",
                dbpia("NODE12061232"),
                "A graph transformer and an LSTM forecast sector counts in the Incheon FIR. On the test set, MSE is 2.99 and MAE is 1.24.",
                "/figures/sector-model.png",
                "Graph transformer and a temporal encoder forecasting sector counts",
            ),
            publication(
                "Estimating ATC Intervention Based on Aircraft Trajectory Using Graph Neural Network",
                "/research/atc-count/",
                "Seungjin Lee, Nahyun Kim, and Keumjin Lee.",
                "KSAS Fall Conference, 2024, pp. 290–291",
                dbpia("NODE12061131"),
                "A graph transformer estimates the instruction count from the track. Test MAE is 0.5448, against 0.7271 for an attention LSTM.",
                "/figures/gnn-model.png",
                "Graph transformer with gated residual connections",
            ),
        ]
    )
    fall_2023 = publication(
        "A Study on Longitudinal Separation Minima for UAM (Urban Air Mobility) Using Reich CRM (Collision Risk Model)",
        "/research/uam/",
        "Jooyoung Kim, Nahyun Kim, and Keumjin Lee.",
        "KSAS Fall Conference, 2023, pp. 563–564",
        dbpia("NODE11657988"),
        "Reich collision risk on a 30 km Han River corridor. For a gamma buffer of shape 2, the separation that meets a target of 1e-9 runs from 0.523 min to 6.604 min as navigation accuracy goes from 0.1 to 1.0.",
        "/figures/uam-reich-crm.png",
        "Longitudinal collision risk curves and gamma buffers for UAM separation minima",
    )
    projects = "\n".join(
        [
            project(
                "Dec 2025 – Apr 2026",
                "SKAI: Agentic Monitoring System for Flight Dispatch",
                "/research/skai/",
                "Startup · Aeronity, CTO",
                "Frontend and backend for a multi-agent dispatcher monitor, deployed on a free Render server. Track, voice, procedures, and schedule repair. Shown at the 2nd Aviation Day in 2025.",
                ["Startup", "Multi-agent", "Render"],
            ),
            project(
                "Jan 2026 – May 2026",
                "Ontology for Irregular Airline Operations Procedures",
                "/research/ontology/",
                "Aeronity",
                "OCC scenario text was turned into an OWL ontology and checked with competency questions. gpt-4o-mini then answered a fire-procedure question from the SPARQL bindings instead of a generic briefing.",
                ["Ontology", "SPARQL"],
            ),
            project(
                "Jan 2025 – Feb 2025",
                "RAG for Aviation Documents",
                "/research/self-rag/",
                f'Internship · <a href="{SKT}">SK Telecom</a>, UAM Tech',
                "Document parsing during the internship, then a CRAG loop that scores retrieval with RAGAS and revises the search at or below 0.65.",
                ["Internship", "CRAG", "AIP"],
            ),
        ]
    )
    body = f"""
    <section class="section" id="about">
      <h2>About</h2>
      <p>I'm a research assistant in the <a href="{LAB}">Air Transportation Modeling and Control Laboratory</a> at <a href="{KAU}">Korea Aerospace University</a>, working with Prof. Keumjin Lee. I'm also an AI engineer and co-founder at Aeronity. I care about research that is built with application in mind, not only with publication.</p>
      <p>Many trajectory prediction models appear in the academic literature, yet controllers and flight dispatchers rarely use them in practice. The gap is often not accuracy alone, but fit: the models do not match the information practitioners need, when they need it, or how they actually decide. To keep my work grounded in those needs, I interview practitioners and study their workflows so I can see what evidence they rely on and how they put it together before they act.</p>
      <p>My research goal is to build AI agents that support situational awareness in air traffic operations. Most systems used in practice still emphasize rendering and displaying information, so practitioners must sift through a large volume of data, piece together what matters, and interpret it before they can act. I want to move toward agentic systems that follow how practitioners reason: surface the grounds for a decision as soon as they are needed, and enable choices grounded in anticipated futures and quantitative analysis.</p>
      <p class="interest-label"><strong>Research interests</strong></p>
      <ul class="chips interests">
        <li>Air Traffic Management</li>
        <li>Terminal Area Operations</li>
        <li>Aircraft Trajectory Prediction</li>
        <li>Advanced Air Mobility</li>
        <li>Aeronautical Information Management</li>
        <li>Operational Decision Support</li>
      </ul>
    </section>
    <section class="section" id="publications">
      <h2>Publications</h2>
      {thesis}
      {spring_2025}
      {fall_2024}
      {fall_2023}
    </section>
    <section class="section" id="projects">
      <h2>Projects</h2>
      {projects}
    </section>
    <section class="section" id="awards">
      <h2>Awards</h2>
      {award(
          "24 Jun 2026",
          "Grand Prize, Land Transport AI Solution Challenge",
          "Team lead, with Hangyeol Seon and Taejung Kwon",
          f'An agent that reads Incheon delay records, weather, and NOTAMs against travel-insurance clauses, and says whether a claim is plausible and on what basis. Awarded the grand prize. Covered in the <a href="{LAB_NEWS}">laboratory news</a>.',
          "/figures/award-aeroeye.jpg",
          "Grand prize ceremony for the Land Transport AI Solution Challenge",
          "/research/aeroeye/",
      )}
      {award(
          "14 Aug 2026",
          "Excellence Award, Korail X Incheon Airport Hackathon 2026",
          "Backend · flight, rail, and bus on an arrival day",
          "Touchdown plans the day from an Incheon arrival through rail and bus. The language model reads the request. A constraint solver writes the timetable. Excellence award.",
          "/figures/award-naeilro.jpg",
          "Excellence award ceremony at the Korail and Incheon Airport hackathon",
          "/research/touchdown/",
      )}
    </section>
    <section class="section" id="patent">
      <h2>Patent</h2>
      <article class="entry">
        <div>
          <h3>Hierarchical Artificial Intelligence Multi-Agent Apparatus and Method for Processing Complex Queries</h3>
          <p class="where">Application 10-2026-0191749 · Korea Aerospace University Industry-Academic Cooperation Foundation</p>
          <p>Inventors: Keumjin Lee, Nahyun Kim, Seungjin Lee. Filed on 7 October 2026. This is an application, not a granted patent.</p>
        </div>
        <p class="when">7 Oct 2026</p>
      </article>
    </section>
    """
    description = "Nahyun Kim, researcher at the Air Transportation Modeling and Control Laboratory, Korea Aerospace University. Learning systems for air traffic decisions."
    return layout("Nahyun Kim", description, body, home=True)


def not_found() -> str:
    body = """
    <section class="section">
      <h2>404</h2>
      <h1 class="missing">This page is not on the site.</h1>
      <p><a href="/">Back to the portfolio</a></p>
    </section>
    """
    return layout("Page not found", "This page is not on Nahyun Kim's research portfolio.", body)


def main() -> None:
    (ROOT / "index.html").write_text(home(), encoding="utf-8")
    (ROOT / "404.html").write_text(not_found(), encoding="utf-8")
    for page in RESEARCH:
        folder = ROOT / "research" / page["slug"]
        folder.mkdir(parents=True, exist_ok=True)
        (folder / "index.html").write_text(research_page(page), encoding="utf-8")
    (ROOT / ".nojekyll").write_text("", encoding="utf-8")
    print(f"Wrote home and {len(RESEARCH)} research pages.")


if __name__ == "__main__":
    main()
