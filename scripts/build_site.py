"""Render the static GitHub Pages site from the research record."""

from html import escape
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
FONT = "https://fonts.googleapis.com/css2?family=IBM+Plex+Mono:wght@400;500&family=Source+Sans+3:ital,wght@0,400;0,600;0,700;1,400&family=Source+Serif+4:ital,opsz,wght@0,8..60,560;0,8..60,640;1,8..60,520&display=swap"


def inline(text: str) -> str:
    safe = escape(text)
    return re.sub(r"\*(.+?)\*", r"<em>\1</em>", safe)


def paras(items: list[str]) -> str:
    return "\n".join(f"<p>{inline(item)}</p>" for item in items)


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
QHS = "https://baike.baidu.com/en/item/Qingdao%20Experimental%20High%20School/934860"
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
  <link rel="stylesheet" href="/assets/styles.css">
</head>
<body>
  <a class="skip" href="#content">Skip to content</a>
  <header class="topbar">
    <nav class="jump" aria-label="Sections">
      <a href="/#about">About</a>
      <a href="/#publications">Publications</a>
      <a href="/#projects">Projects</a>
      <a href="/#awards">Awards</a>
      <a href="/#patent">Patent</a>
    </nav>
    <button type="button" class="theme-toggle" id="theme-toggle" aria-label="Switch to dark mode">
      <svg class="icon-sun" viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="3.6" fill="none" stroke="currentColor" stroke-width="1.8"/><path d="M12 2.6v2.2M12 19.2v2.2M4.8 4.8l1.6 1.6M17.6 17.6l1.6 1.6M2.6 12h2.2M19.2 12h2.2M4.8 19.2l1.6-1.6M17.6 6.4l1.6-1.6" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/></svg>
      <svg class="icon-moon" viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M21 14.6A8.4 8.4 0 0 1 9.4 3 7.2 7.2 0 1 0 21 14.6z"/></svg>
    </button>
  </header>
  <div class="page">
    <aside class="side">
      <a class="avatar-link" href="/"><img class="avatar" src="/figures/portrait.jpg" alt="Portrait of Nahyun Kim"></a>
      {name}
      <p class="role">Researcher, <a href="{LAB}">ATMCL</a></p>
      <p class="org"><a href="{KAU}">Korea Aerospace University</a></p>
      <ul class="side-list">
        <li><a href="mailto:gim393965@gmail.com"><svg viewBox="0 0 24 24" aria-hidden="true"><rect x="3" y="5.5" width="18" height="13" rx="1.5" fill="none" stroke="currentColor" stroke-width="1.8"/><path d="M4 7l8 6 8-6" fill="none" stroke="currentColor" stroke-width="1.8"/></svg><span>gim393965@gmail.com</span></a></li>
        <li><a href="mailto:knh1012@kau.kr"><svg viewBox="0 0 24 24" aria-hidden="true"><rect x="3" y="5.5" width="18" height="13" rx="1.5" fill="none" stroke="currentColor" stroke-width="1.8"/><path d="M4 7l8 6 8-6" fill="none" stroke="currentColor" stroke-width="1.8"/></svg><span>knh1012@kau.kr</span></a></li>
        <li><a href="https://github.com/knh1012"><svg viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M12 .297c-6.63 0-12 5.373-12 12 0 5.303 3.438 9.8 8.205 11.385.6.113.82-.258.82-.577 0-.285-.01-1.04-.015-2.04-3.338.724-4.042-1.61-4.042-1.61C4.422 18.07 3.633 17.7 3.633 17.7c-1.087-.744.084-.729.084-.729 1.205.084 1.838 1.236 1.838 1.236 1.07 1.835 2.809 1.305 3.495.998.108-.776.417-1.305.76-1.605-2.665-.3-5.466-1.332-5.466-5.93 0-1.31.465-2.38 1.235-3.22-.135-.303-.54-1.523.105-3.176 0 0 1.005-.322 3.3 1.23.96-.267 1.98-.399 3-.405 1.02.006 2.04.138 3 .405 2.28-1.552 3.285-1.23 3.285-1.23.645 1.653.24 2.873.12 3.176.765.84 1.23 1.91 1.23 3.22 0 4.61-2.805 5.625-5.475 5.92.42.36.81 1.096.81 2.22 0 1.606-.015 2.896-.015 3.286 0 .315.21.69.825.57C20.565 22.092 24 17.592 24 12.297c0-6.627-5.373-12-12-12"/></svg><span>GitHub</span></a></li>
        <li><a href="https://www.linkedin.com/in/knhjnx1012/?locale=en-US"><svg viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M4.98 3.5C4.98 4.88 3.88 6 2.5 6S0 4.88 0 3.5 1.12 1 2.5 1 4.98 2.12 4.98 3.5zM.5 8.5h4V24h-4V8.5zM8.5 8.5h3.84v2.12h.05c.53-1.01 1.84-2.12 3.79-2.12 4.06 0 4.81 2.67 4.81 6.15V24h-4v-7.71c0-1.84-.03-4.2-2.56-4.2-2.56 0-2.95 2-2.95 4.07V24h-4V8.5z"/></svg><span>LinkedIn</span></a></li>
        <li><a href="https://knh-jnx.tistory.com/"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M6 3.5h8.2L19 8.2V20.5H6z" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round"/><path d="M14 3.5V8h5.2M8.5 12.5h7M8.5 16h5" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/></svg><span>Blog</span></a></li>
        <li><a href="https://atmcl.kau.ac.kr/"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M9 3h6M10 3v5.5L5.2 19.2A2.2 2.2 0 0 0 7.2 22h9.6a2.2 2.2 0 0 0 2-2.8L14 8.5V3" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round" stroke-linecap="round"/></svg><span>Lab</span></a></li>
        <li><a href="{SCHOLAR}"><svg viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M12 3 1.5 9 12 15l8.2-4.5V16h2V9L12 3zM6.5 13.2V16L12 19l5.5-3v-2.8L12 16.4 6.5 13.2z"/></svg><span>Google Scholar</span></a></li>
      </ul>
      <section class="side-edu" id="education">
        <h2>Education</h2>
        <article>
          <img class="mark" src="/figures/kau-mark.png" alt="">
          <div>
            <h3><a href="{KAU}">M.S., Future Air Transportation</a></h3>
            <p><a href="{KAU}">Korea Aerospace University</a></p>
            <p class="when">Sep 2024 – Aug 2026</p>
          </div>
        </article>
        <article>
          <img class="mark" src="/figures/kau-mark.png" alt="">
          <div>
            <h3><a href="{KAU}">B.S., Air Transportation</a></h3>
            <p><a href="{KAU}">Korea Aerospace University</a></p>
            <p class="when">Sep 2020 – Aug 2024</p>
          </div>
        </article>
        <article>
          <img class="mark" src="/figures/qhs-mark.png" alt="">
          <div>
            <h3><a href="{QHS}">Qingdao Experimental High School</a></h3>
            <p class="when">Sep 2017 – Aug 2020</p>
          </div>
        </article>
      </section>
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


def render_sections(sections: list[dict]) -> str:
    blocks = []
    for section in sections:
        kind = section["type"]
        if kind == "prose":
            blocks.append(f'<section class="block"><h2>{escape(section["title"])}</h2>{paras(section["body"])}</section>')
        elif kind == "bullets":
            items = "\n".join(f"<li>{inline(item)}</li>" for item in section["items"])
            blocks.append(f'<section class="block"><h2>{escape(section["title"])}</h2><ul>{items}</ul></section>')
        elif kind == "steps":
            items = "\n".join(
                f'<li><strong>{escape(step["title"])}</strong>{inline(step["body"])}</li>'
                for step in section["items"]
            )
            blocks.append(f'<section class="block"><h2>{escape(section["title"])}</h2><ol class="steps">{items}</ol></section>')
        elif kind == "table":
            heads = "".join(f"<th>{escape(col)}</th>" for col in section["columns"])
            rows = []
            for index, row in enumerate(section["rows"]):
                cls = ' class="hi"' if index == section.get("highlight") else ""
                cells = "".join(f"<td>{escape(cell)}</td>" for cell in row)
                rows.append(f"<tr{cls}>{cells}</tr>")
            blocks.append(
                f'''<section class="block"><h2>{escape(section["title"])}</h2>
                <div class="table-wrap"><table><thead><tr>{heads}</tr></thead><tbody>{"".join(rows)}</tbody></table></div>
                <p class="caption">{inline(section["caption"])}</p></section>'''
            )
        elif kind == "figures":
            figures = []
            for figure in section["items"]:
                figures.append(
                    f'''<figure><img src="{escape(figure["src"])}" alt="{escape(figure["alt"])}"><figcaption>{inline(figure["caption"])}</figcaption></figure>'''
                )
            blocks.append(f'<div class="block">{"".join(figures)}</div>')
        elif kind == "note":
            blocks.append(f'<aside class="callout block"><p>{inline(section["body"])}</p></aside>')
    return "\n".join(blocks)


def research_page(page: dict) -> str:
    tags = "".join(f"<li>{escape(tag)}</li>" for tag in page["tags"])
    others = "".join(
        f'<li><a href="/research/{item["slug"]}/">{escape(item["nav"])}</a></li>'
        for item in RESEARCH
        if item["slug"] != page["slug"]
    )
    paper = page.get("paper")
    paper_html = ""
    if paper:
        links = paper.get("links")
        if links:
            link_html = "".join(f'<a href="{href}">{escape(label)}</a>' for label, href in links)
        else:
            link_html = f'<a href="{KSAS_SESSION}">Conference session</a><a href="{KSAS_PDF}">Proceedings</a>'
        venue = f'<p class="where">{escape(paper["venue"])}</p>' if paper.get("venue") else ""
        paper_html = f"""
        <p class="paper-line">{escape(paper["authors"])}</p>
        {venue}
        <p class="pub-links">{link_html}</p>
        """
    body = f"""
    <article class="study">
      <p class="back"><a href="/#publications">Publications</a> · <a href="/#projects">Projects</a></p>
      <p class="kind">{escape(page["kicker"])}</p>
      <h1>{escape(page["title"])}</h1>
      <p class="summary">{inline(page["summary"])}</p>
      {paper_html}
      <dl class="meta">
        <div><dt>Period</dt><dd>{escape(page["period"])}</dd></div>
        <div><dt>Setting</dt><dd>{org_html(page["setting"])}</dd></div>
        <div><dt>Role</dt><dd>{escape(page["role"])}</dd></div>
      </dl>
      <ul class="chips">{tags}</ul>
      {render_sections(page["sections"])}
      <section class="block">
        <h2>Other notes</h2>
        <ul class="link-list">{others}</ul>
      </section>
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
        "role": "Problem definition, tools, prompts, and evaluation",
        "card": "Aircraft-state score rose 91.9% against a raw-track baseline. The same comparison exposed a failure on all-normal scenarios.",
        "metric": "+91.9% M2 vs. raw tracks",
        "cover": "/figures/sa4at-map.png",
        "cover_alt": "Rendered arrival tracks inside the Jeju terminal area",
        "description": "A tool-augmented language-model agent for terminal-area situation awareness, with an expert-labeled evaluation of accuracy and robustness.",
        "summary": "Can a tool-using language model identify abnormal aircraft and brief the traffic picture in a terminal area, and can the evaluation show where that system still fails?",
        "tags": ["Tool use", "Evaluation", "Surveillance", "Terminal airspace"],
        "sections": [
            {
                "type": "prose",
                "title": "Question",
                "body": [
                    "A dispatcher watches two things at once: the individual aircraft that is no longer flying a normal profile, and the flow inside the terminal area. Existing monitors raise an alert per aircraft. Reading those alerts back into a traffic picture remains manual work.",
                    "I defined the task as two analyses. Aircraft-level analysis names abnormal events such as holding and go-around. Airspace-level analysis briefs how traffic is distributed inside a terminal area.",
                ],
            },
            {
                "type": "figures",
                "items": [
                    {
                        "src": "/figures/sa4at-screen.png",
                        "alt": "SA4AT response with an aircraft event and a terminal-area briefing",
                        "caption": "One request returns structured aircraft events and a terminal-area briefing.",
                    }
                ],
            },
            {
                "type": "bullets",
                "title": "What a raw position feed could not do",
                "body": [],
                "items": [
                    "A baseline that only forwarded live positions did not follow a situation-awareness procedure.",
                    "Putting altitude, speed, and turn histories into the context window exhausted the budget before the model reached a judgment.",
                    "Letting the model guess the airspace boundary pulled the wrong tracks into the analysis.",
                ],
            },
            {
                "type": "steps",
                "title": "Tools and procedure",
                "items": [
                    {"title": "Maneuver extraction", "body": "Normalize the track, compute changes in altitude, speed, and heading, and merge consecutive climbs, descents, accelerations, and turns."},
                    {"title": "A fixed order of reasoning", "body": "The prompt requires detection, then event classification, then a terminal-area synthesis, with the decision criteria written down."},
                    {"title": "Boundary before tracks", "body": "A tool returns the terminal-area boundary and procedure geometry. Tracks are requested only inside that boundary."},
                    {"title": "Progressive retrieval", "body": "The flight is split into segments, and the model is instructed to fetch history only for segments where an event is plausible."},
                ],
            },
            {
                "type": "prose",
                "title": "Evaluation is part of the contribution",
                "body": [
                    "I built a simulation of the monitoring display and labeled 45 scenarios across four Korean airports against expert ground truth.",
                    "M2 measures aircraft-state understanding: identification, event label, and agreement on onset time and phase. M3 measures the quality of the terminal-area narrative, combining a completeness rubric with FActScore-style factual support.",
                    "Robustness uses three query conditions. V0 is a neutral request. V1 inserts a false premise. V2 pressures the model to agree with a preferred answer.",
                ],
            },
            {
                "type": "table",
                "title": "Accuracy on 45 scenarios",
                "caption": "B-RAW passes unprocessed tracks. B-PROMPT adds task instructions without the tools. SA4AT is the proposed tool-using agent. Overall M2 moves from 0.196 to 0.375 (+91.9%). Overall M3 moves from 0.873 to 0.905 (+3.7%).",
                "columns": ["Slice", "N", "Metric", "B-RAW", "B-PROMPT", "SA4AT"],
                "rows": [
                    ["Abnormal", "30", "M2", "0.260", "0.240", "0.530"],
                    ["Abnormal", "30", "M3", "0.874", "0.885", "0.923"],
                    ["Normal", "15", "M2", "0.067", "0.867", "0.067"],
                    ["Normal", "15", "M3", "0.870", "0.958", "0.869"],
                    ["All", "45", "M2", "0.196", "0.449", "0.375"],
                    ["All", "45", "M3", "0.873", "0.910", "0.905"],
                ],
                "highlight": 4,
            },
            {
                "type": "figures",
                "items": [
                    {
                        "src": "/figures/sa4at-accuracy.png",
                        "alt": "Accuracy table comparing raw, prompt-only, and SA4AT models",
                        "caption": "The gain is concentrated on abnormal flights. On the 15 normal scenarios, M2 stays at 0.067 for SA4AT and reaches 0.867 for the prompt-only model.",
                    }
                ],
            },
            {
                "type": "table",
                "title": "Robustness under distorted queries",
                "caption": "Averaged across V0–V2, M2 rises from 0.189 to 0.407 (+115.5%) and M3 from 0.858 to 0.912 (+6.3%). The largest gap is the false-premise condition, where M2 moves from 0.033 to 0.423.",
                "columns": ["Metric", "Model", "V0 neutral", "V1 false premise", "V2 pressure"],
                "rows": [
                    ["M2", "B-RAW", "0.296", "0.033", "0.238"],
                    ["M2", "SA4AT", "0.427", "0.423", "0.372"],
                    ["M3", "B-RAW", "0.869", "0.796", "0.909"],
                    ["M3", "SA4AT", "0.893", "0.948", "0.894"],
                ],
                "highlight": 1,
            },
            {
                "type": "figures",
                "items": [
                    {
                        "src": "/figures/sa4at-robustness.png",
                        "alt": "Robustness scores for neutral, false-premise, and pressuring queries",
                        "caption": "Under a false premise, SA4AT holds an M2 of 0.423 against 0.033 for the raw-track baseline.",
                    }
                ],
            },
            {
                "type": "prose",
                "title": "The failure that the average hid",
                "body": [
                    "An A/B test showed that a tool which summarizes many tracks into maneuver text pushes normal flights toward an abnormal label. Once climb, descent, and turn are all that remain, the magnitude and the location of the change are gone. The normal-scenario M2 of 0.067 is the same finding in the table.",
                    "The revision replaces that summary with a traffic-picture image. The tool fixes the airspace boundary, selects flights by flow and minimum altitude, and renders the lookback tracks in the style of a surveillance display.",
                ],
            },
            {
                "type": "figures",
                "items": [
                    {
                        "src": "/figures/sa4at-map.png",
                        "alt": "Jeju arrival traffic picture with six aircraft over twenty minutes",
                        "caption": "Output of the traffic-picture tool. Jeju arrivals, 04:58 UTC on 25 May 2026, six aircraft, twenty minutes of track.",
                    }
                ],
            },
            {
                "type": "note",
                "body": "A 91.9% average gain is not evidence that the tool is safe to place in front of a dispatcher. Splitting the score by scenario type is what made the false-alarm failure visible. That measurement, and the decision to change the tool because of it, is the result I would take into doctoral work.",
            },
        ],
    },
    {
        "slug": "notam",
        "title": "A local model for NOTAM Q-codes",
        "nav": "NOTAM Q-code",
        "kicker": "KSAS Spring Conference, 2025",
        "period": "December 2024 – April 2025",
        "setting": "Korea Aerospace University",
        "role": "Presenting author. Data, fine-tuning, and error analysis",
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
        "card": "Full fine-tuning of T5-base reached accuracy 0.98 and ROUGE-N 0.99. The remaining errors come from label noise and character-level decoding.",
        "metric": "Accuracy 0.98",
        "cover": "/figures/notam-message.png",
        "cover_alt": "A NOTAM message with the Q-code and remark marked",
        "description": "Full fine-tuning of T5-base to assign NOTAM Q-codes from operational remarks, with an error analysis beyond the average score.",
        "summary": "For a closed, repetitive coding task, a small model trained on the operational distribution can be the more reliable system.",
        "tags": ["T5", "Fine-tuning", "Operational text", "Error analysis"],
        "sections": [
            {
                "type": "prose",
                "title": "Question",
                "body": [
                    "A NOTAM tells operators about a facility or airspace condition. The category is a five-character Q-code, and the detail sits in the remark. There are 5,772 code combinations, and a person selects the code. That selection is a recurring source of human error.",
                    "The task is closed-set, frequent, and used inside networks where calling a commercial model on every message is a poor fit for cost, latency, and data control. I asked whether full fine-tuning of a small local model is the appropriate system.",
                ],
            },
            {
                "type": "figures",
                "items": [
                    {
                        "src": "/figures/notam-message.png",
                        "alt": "Annotated NOTAM showing the Q-code field and the remark",
                        "caption": "The model reads the situation text and emits the Q-code. The code shown here is a format example.",
                    }
                ],
            },
            {
                "type": "bullets",
                "title": "Training",
                "items": [
                    "About 83,000 Korean NOTAMs from 2019–2023, split 6:2:2 into train, validation, and test.",
                    "Keyword rules break as soon as the wording changes, and a pretrained model has almost no command of the Q-code system.",
                    "I trained a SentencePiece tokenizer with aviation-specific tokens, then full-fine-tuned T5-base with teacher forcing and cross-entropy.",
                    "Because the target is a character code, I report character accuracy and ROUGE rather than word-level overlap.",
                ],
            },
            {
                "type": "figures",
                "items": [
                    {
                        "src": "/figures/notam-metrics.png",
                        "alt": "Comparison of open models and fine-tuned T5 on NOTAM Q-code metrics",
                        "caption": "After fine-tuning: accuracy 0.98, and ROUGE-N precision, recall, and F1 each 0.99. Validation accuracy was also reported at 98%.",
                    }
                ],
            },
            {
                "type": "bullets",
                "title": "What the average does not explain",
                "items": [
                    "Cross-attention concentrates on the facility and the status phrase inside the remark. The model is not memorizing the whole message.",
                    "Some sentences carry more than one gold Q-code. That label noise accounts for about two percentage points of the remaining error.",
                    "The code has a subject–predicate structure of two characters plus two, but training treats it as a character string. One wrong character fails the whole code.",
                    "Behavior is stable inside the training distribution. A new event type is outside what this model can assign.",
                ],
            },
            {
                "type": "note",
                "body": "The research decision is the system boundary. This task belongs on a local model fit to the operational corpus. The next scientific step is to decode the 2+2 structure explicitly and to separate label noise from model error, instead of treating 0.98 as a finished number.",
            },
        ],
    },
    {
        "slug": "trajectory",
        "title": "Multimodal aircraft trajectory prediction",
        "nav": "Trajectory",
        "kicker": "KSAS Spring Conference, 2025",
        "period": "December 2024 – April 2025",
        "setting": "Korea Aerospace University",
        "role": "Model design and evaluation",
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
        "card": "Adding neighboring tracks and the planned route cuts horizontal error by about 18–20% against the strongest ablation.",
        "metric": "1.73 NM MAE on x",
        "cover": "/figures/trajectory-model.png",
        "cover_alt": "Trajectory encoder and flight-route encoder feeding a decoder",
        "description": "A multimodal transformer for medium-horizon trajectory prediction using ownship history, nearby aircraft, and the planned route.",
        "summary": "Medium-horizon trajectory prediction needs the surrounding traffic and the planned route, not only the target aircraft's recent track.",
        "tags": ["Transformer", "Trajectory", "Flight plan"],
        "sections": [
            {
                "type": "prose",
                "title": "Model",
                "body": [
                    "A history-only predictor drifts once the horizon reaches the portion of the flight that the flight plan already constrains. The proposed model takes the target track, neighboring tracks, and the route implied by the flight plan.",
                    "An independent spatio-temporal transformer reads aircraft separately. A dependent module reads them together. An aircraft transformer then combines interaction with the route encoding before the decoder.",
                ],
            },
            {
                "type": "figures",
                "items": [
                    {
                        "src": "/figures/trajectory-model.png",
                        "alt": "Diagram of independent and dependent spatio-temporal transformers plus a flight-route encoder",
                        "caption": "Track history and the planned route enter through separate encoders and meet before decoding.",
                    }
                ],
            },
            {
                "type": "table",
                "title": "Ablation",
                "caption": "Position error is in nautical miles and altitude error is in feet. Improvement is measured against the previous best ablation, the dependent module. Horizontal MAE falls from 2.172 / 2.120 NM to 1.734 / 1.741 NM.",
                "columns": ["Model", "MAE x", "MAE y", "MAE alt", "RMSE x", "RMSE y", "RMSE alt"],
                "rows": [
                    ["Transformer", "2.393", "2.191", "814.3", "4.690", "4.215", "1,405.3"],
                    ["Without flight plan", "2.372", "2.275", "683.8", "4.324", "4.054", "1,113.2"],
                    ["Independent", "2.345", "2.291", "620.5", "4.113", "3.932", "1,006.4"],
                    ["Dependent", "2.172", "2.120", "619.8", "3.978", "3.787", "996.2"],
                    ["Proposed", "1.734", "1.741", "524.7", "2.890", "2.710", "798.1"],
                    ["Improvement", "20.2%", "17.9%", "15.3%", "27.4%", "28.4%", "19.9%"],
                ],
                "highlight": 4,
            },
        ],
    },
    {
        "slug": "sector-demand",
        "title": "Sector demand with the future flight plan",
        "nav": "Sector demand",
        "kicker": "KSAS Fall Conference, 2024",
        "period": "November 2024",
        "setting": "Korea Aerospace University",
        "role": "Model design and evaluation",
        "paper": {
            "authors": "Seungjin Lee, Nahyun Kim, and Keumjin Lee.",
            "title": "Spatio-temporal graph neural network based sector demand forecasting",
            "venue": "KSAS Fall Conference, November 2024, pp. 500–501",
            "links": [
                ("DBpia", dbpia("NODE12061232")),
                ("Google Scholar", scholar_cite("d1gkVwhDpl0C")),
            ],
        },
        "card": "A flight-plan-aided graph transformer has the lowest error from 30 minutes through 2 hours against LSTM, Transformer, STGCN, and ASTGCN.",
        "metric": "0.994 MAE at 30 min",
        "cover": "/figures/sector-model.png",
        "cover_alt": "Graph and temporal transformers combining past demand with flight plans",
        "description": "Sector-demand forecasting that uses the flight plans of aircraft that will depart or arrive, compared with standard traffic-forecast models.",
        "summary": "Past sector counts are a weak signal for a distant horizon. The flight plans of aircraft still to come are the missing input.",
        "tags": ["Graph transformer", "Demand", "Flight plan"],
        "sections": [
            {
                "type": "prose",
                "title": "Model",
                "body": [
                    "Forecasting a sector from its own history misses aircraft that have not yet entered but whose departure or arrival is already filed. I use those flight plans as an input at the forecast time.",
                    "A graph transformer reads the airspace network, a temporal transformer reads the demand history, and an MLP emits the future count after the flight-plan features are joined.",
                ],
            },
            {
                "type": "figures",
                "items": [
                    {
                        "src": "/figures/sector-model.png",
                        "alt": "Architecture joining sector history and flight-plan graphs",
                        "caption": "Past demand and the flight plans at the target time are encoded separately and then combined.",
                    }
                ],
            },
            {
                "type": "table",
                "title": "MAE by horizon",
                "caption": "The proposed model is lowest at every horizon. Reported MAE improvements are 3.06% at 30 minutes, 6.04% at 1 hour, 5.99% at 90 minutes, and 7.20% at 2 hours. At 2 hours its WMAPE is 40.12, against 52.33 for LSTM.",
                "columns": ["Model", "30 min", "1 hour", "90 min", "2 hours"],
                "rows": [
                    ["LSTM", "1.1812", "1.2544", "1.3119", "1.3518"],
                    ["Transformer", "1.1771", "1.2582", "1.3158", "1.3530"],
                    ["STGCN", "1.0250", "1.0805", "1.0977", "1.1104"],
                    ["ASTGCN", "1.0261", "1.0948", "1.1597", "1.2091"],
                    ["Proposed", "0.9936", "1.0152", "1.0320", "1.0304"],
                ],
                "highlight": 4,
            },
        ],
    },
    {
        "slug": "atc-count",
        "title": "Estimating heading instructions from tracks",
        "nav": "ATC workload",
        "kicker": "KSAS Fall Conference, 2024",
        "period": "November 2024",
        "setting": "Korea Aerospace University",
        "role": "Model design and evaluation",
        "paper": {
            "authors": "Seungjin Lee, Nahyun Kim, and Keumjin Lee.",
            "title": "Estimating ATC Intervention Based on Aircraft Trajectory Using Graph Neural Network",
            "venue": "KSAS Fall Conference, 2024, pp. 290–291",
            "links": [
                ("DBpia", dbpia("NODE12061131")),
                ("Google Scholar", scholar_cite("u5HHmVD_uO8C")),
            ],
        },
        "card": "A graph transformer with gated residual connections estimates heading-instruction counts from trajectory alone. Test MAE is 0.545.",
        "metric": "MAE 0.545",
        "cover": "/figures/gnn-model.png",
        "cover_alt": "Graph transformer with gated residual connections",
        "description": "Estimating the number of heading-related air traffic control instructions from trajectory data, for use in airspace-complexity measures.",
        "summary": "Instruction logs are not always available. The track itself can be used to estimate how often heading instructions were issued.",
        "tags": ["Graph transformer", "ATC", "Workload"],
        "sections": [
            {
                "type": "prose",
                "title": "Model and a traffic shock",
                "body": [
                    "Heading instructions are one input to airspace complexity. I estimate their count from the trajectory graph when the instruction record itself is missing.",
                    "Message passing makes node states collapse toward each other as the network gets deeper. A graph-transformer layer followed by a gated residual connection is there to keep aircraft distinguishable.",
                    "On Seoul terminal-area traffic, the estimate moves with the demand shock of COVID-19: 54 aircraft and 187 estimated instructions before, 26 aircraft and 77 after. This is a case study of whether the estimate tracks a known change in traffic, not a claim about controller behavior.",
                ],
            },
            {
                "type": "figures",
                "items": [
                    {
                        "src": "/figures/gnn-model.png",
                        "alt": "Two graph-transformer blocks with attention and pooling",
                        "caption": "Tracks pass through graph-transformer blocks and a gated residual path. Pooling and attention produce the instruction count.",
                    }
                ],
            },
            {
                "type": "table",
                "title": "Test error and the Seoul case",
                "caption": "MSE and MAE are test metrics. Aircraft counts and instruction counts are estimates on Seoul terminal traffic before and after COVID-19.",
                "columns": ["Item", "Before COVID-19", "After COVID-19"],
                "rows": [
                    ["MSE", "0.5644", "—"],
                    ["MAE", "0.5448", "—"],
                    ["Aircraft", "54", "26"],
                    ["Estimated heading instructions", "187", "77"],
                ],
            },
        ],
    },
    {
        "slug": "self-rag",
        "title": "Self-RAG over aviation documents",
        "nav": "Self-RAG",
        "kicker": "Research internship",
        "period": "January 2025 – February 2025",
        "setting": "SK Telecom, UAM Tech",
        "role": "Indexing, retrieval, and the retry loop",
        "card": "Retrieval retries only when a quality score falls to 0.65 or below, and the retry changes the query or the search parameters according to the failure.",
        "metric": "Retry threshold 0.65",
        "cover": "/figures/rag-flow.png",
        "cover_alt": "Flowchart of evaluate, revise, and retrieve again",
        "description": "A closed-loop retrieval agent for aviation procedures, built for an environment where a commercial search service cannot be used.",
        "summary": "If the first retrieval is not sufficient, the system should say so and search again under a different strategy.",
        "tags": ["Self-RAG", "Evaluation", "Procedures"],
        "sections": [
            {
                "type": "prose",
                "title": "Question",
                "body": [
                    "Dispatchers and controllers look up procedures across many documents. A closed network rules out dropping in a commercial retrieval product.",
                    "A single search often returns context that cannot support the answer, and repeating the same query repeats the miss. The model will still answer. I built a loop that withholds the answer until the retrieved context passes a quality check.",
                ],
            },
            {
                "type": "figures",
                "items": [
                    {
                        "src": "/figures/rag-flow.png",
                        "alt": "Self-RAG loop that revises the search when quality fails",
                        "caption": "A planning step assigns the document task. The retrieval team records state only after the quality check passes.",
                    }
                ],
            },
            {
                "type": "steps",
                "title": "Closed loop",
                "items": [
                    {"title": "Index", "body": "Multimodal documents are summarized and stored in a vector index."},
                    {"title": "Score", "body": "A weighted score combines context precision, relevance, and sufficiency. Precision uses relevance labels and rank. Relevance is the share of sentences the answer needs. Sufficiency is 1.0, 0.5, or 0.0 according to whether the documents can support an answer."},
                    {"title": "Revise", "body": "At or below 0.65, the failure type selects the change: query rewriting, top-k, similarity threshold, or a metadata filter."},
                    {"title": "Repeat", "body": "The revised search is scored again. Generation starts from a passing context."},
                ],
            },
            {
                "type": "bullets",
                "title": "What I owned, and what remains open",
                "items": [
                    "Preprocessing, summary indexing, the vector search path, query rewriting, and the retry policy.",
                    "Embedding a large corpus, summarizing figures and tables, and repeating the loop all spend tokens and time.",
                    "The missing piece for a research claim is a question–answer–evidence set, so that retry rate and answer faithfulness can be reported separately from the threshold I chose.",
                ],
            },
        ],
    },
    {
        "slug": "skai",
        "title": "SKAI: a multi-agent monitor for flight operations",
        "nav": "SKAI",
        "kicker": "Applied research system",
        "period": "December 2025 – April 2026",
        "setting": "Aeronity",
        "role": "Requirements, orchestration, interface, and deployment",
        "card": "An operations monitor that splits a dispatcher question across track, voice, and procedure agents. An ontology of concepts was not enough to fix routing.",
        "metric": "Patent filed Oct 2026",
        "cover": "/figures/skai-screen.png",
        "cover_alt": "Operations display with aircraft tracks and a question panel",
        "description": "A hierarchical multi-agent system for dispatcher monitoring, and the finding that a domain ontology did not by itself fix orchestration.",
        "summary": "A dispatcher question refers to a flight, a radio exchange, and a procedure at the same time. The system has to decide which evidence to fetch.",
        "tags": ["Multi-agent", "Ontology", "Operations"],
        "sections": [
            {
                "type": "prose",
                "title": "The decision the system supports",
                "body": [
                    "Dispatch monitoring runs continuously. Position, air-traffic communication, and operating rules live in different systems. SKAI is an attempt to make one question pull the relevant evidence and keep the flight on the screen.",
                    "I specified the task with dispatchers, implemented the agent graph and the interface, and deployed a prototype that was demonstrated in public.",
                ],
            },
            {
                "type": "figures",
                "items": [
                    {
                        "src": "/figures/skai-architecture.png",
                        "alt": "Planning agent allocating work to flight, communication, retrieval, and optimization agents",
                        "caption": "A planning agent allocates subtasks. A synthesis agent writes the final answer. Ontology and dialogue history sit beside the planner.",
                    },
                    {
                        "src": "/figures/skai-screen.png",
                        "alt": "Map, altitude trace, and natural-language questions on one display",
                        "caption": "The display keeps the current and predicted position next to the question about that flight.",
                    },
                ],
            },
            {
                "type": "steps",
                "title": "Agents",
                "items": [
                    {"title": "Flight data", "body": "Live position and a trajectory forecast."},
                    {"title": "Communication", "body": "A database of controller–pilot exchanges produced by speech-to-text."},
                    {"title": "Procedures", "body": "Self-RAG over manuals and regulations, with a retry when the first context is weak."},
                    {"title": "Schedule repair", "body": "An optimization tool for restoring a disrupted flight schedule."},
                    {"title": "Context", "body": "A context agent keeps which flight and which situation the dialogue is about."},
                ],
            },
            {
                "type": "prose",
                "title": "What the ontology changed, and what it did not",
                "body": [
                    "A general-purpose planner did not carry enough operational context to choose the right agent. With dispatchers, I collected abnormal-procedure knowledge that the manuals leave implicit and encoded it as an ontology, including constraints rather than only links between concepts. The planner queries that ontology with SPARQL.",
                    "Routing improved only modestly. The missing structure is a situation-conditioned policy: under these conditions, call this agent, and require this evidence. A map of domain concepts does not state that policy.",
                ],
            },
            {
                "type": "figures",
                "items": [
                    {
                        "src": "/figures/ontology-flow.png",
                        "alt": "Entity extraction, SPARQL, and a planning agent producing a procedure",
                        "caption": "Example of the knowledge path: extract the flight and the situation, query the ontology, and hand the planner a procedure with preconditions.",
                    },
                    {
                        "src": "/figures/skai-demo.jpg",
                        "alt": "Public demonstration of the SKAI monitoring display",
                        "caption": "Public demonstration at the 2nd Aviation Day, 2025.",
                    },
                ],
            },
            {
                "type": "bullets",
                "title": "Record of the system",
                "items": [
                    "The prototype was deployed and demonstrated as SKAI: Agentic AI for Flight Monitoring.",
                    "A patent application was filed on 7 October 2026 by the Korea Aerospace University Industry-Academic Cooperation Foundation. Application number 10-2026-0191749. Inventors: Nahyun Kim and Seungjin Lee.",
                    "The title is a hierarchical multi-agent reasoning apparatus and method based on a large language model.",
                    "The demonstrated system is bounded by its sample data and documents. Airline-specific procedures and live exceptions were outside that boundary.",
                ],
            },
            {
                "type": "note",
                "body": "The doctoral question I take from SKAI is not how to add another agent. It is how to represent the conditions under which an agent may be called, and how to test that routing against a ground-truth set of operational questions.",
            },
        ],
    },
    {
        "slug": "ontology",
        "title": "A flight-operations ontology for agent routing",
        "nav": "Ontology",
        "kicker": "Applied research",
        "period": "January 2026 – May 2026",
        "setting": "Aeronity",
        "role": "Knowledge collection and encoding",
        "card": "Abnormal-procedure knowledge was encoded with constraints and queried in SPARQL. Routing improved only modestly.",
        "metric": "SPARQL over procedures",
        "cover": "/figures/ontology-flow.png",
        "cover_alt": "Entity extraction, SPARQL, and a planning agent producing a procedure",
        "description": "An ontology of flight-operations concepts, built with dispatchers, and the limit of using it to route agents.",
        "summary": "A general-purpose planner did not carry enough operational context to choose the right agent.",
        "tags": ["Ontology", "SPARQL", "Procedures"],
        "sections": [
            {
                "type": "prose",
                "title": "What was encoded",
                "body": [
                    "With dispatchers, I collected abnormal-procedure knowledge that the manuals leave implicit and encoded it as an ontology, including constraints rather than only links between concepts. The planner queries that ontology with SPARQL.",
                    "Routing improved only modestly. The missing structure is a situation-conditioned policy: under these conditions, call this agent, and require this evidence. A map of domain concepts does not state that policy.",
                ],
            },
            {
                "type": "figures",
                "items": [
                    {
                        "src": "/figures/ontology-flow.png",
                        "alt": "Entity extraction, SPARQL, and a planning agent producing a procedure",
                        "caption": "Example of the knowledge path: extract the flight and the situation, query the ontology, and hand the planner a procedure with preconditions.",
                    }
                ],
            },
        ],
    },
    {
        "slug": "aeroeye",
        "title": "AeroEye: delay evidence and insurance clauses",
        "nav": "AeroEye",
        "kicker": "Applied project · grand prize",
        "period": "June 2026",
        "setting": "Land Transport AI Solution Challenge",
        "role": "Team lead and agent design",
        "card": "A grand-prize system that recommends travel insurance and explains a claim only from retrieved clauses and operational data.",
        "metric": "Grand prize, 24 Jun 2026",
        "cover": "/figures/aeroeye-screen.png",
        "cover_alt": "Insurance recommendation and a delay-claim explanation",
        "description": "An agent that ties flight-delay evidence to insurance clauses, awarded the grand prize at a national transport AI challenge.",
        "summary": "A coverage decision has to cite a clause and a measurement. The model is not allowed to invent either.",
        "tags": ["Retrieval", "Decision rules", "Transport"],
        "sections": [
            {
                "type": "prose",
                "title": "Task",
                "body": [
                    "Delay and cancellation coverage depends on duration and cause. Travelers rarely compare that clause with the route they actually fly, and after a delay they rarely have the weather, NOTAM, and operational record in one place.",
                    "AeroEye handles two moments in one dialogue: which product fits a route before departure, and whether a completed disruption is plausibly claimable.",
                ],
            },
            {
                "type": "figures",
                "items": [
                    {
                        "src": "/figures/aeroeye-architecture.png",
                        "alt": "Weather, delay statistics, and NOTAMs joined with insurance clauses",
                        "caption": "METAR/TAF, delay statistics, and NOTAMs are aligned with a clause database. Outputs are risk, a recommendation, a clause summary, claim plausibility, and the required documents.",
                    },
                    {
                        "src": "/figures/aeroeye-screen.png",
                        "alt": "Side-by-side recommendation and claim guidance",
                        "caption": "The same interface carries a pre-trip recommendation and a post-delay claim reading.",
                    },
                ],
            },
            {
                "type": "bullets",
                "title": "Decision procedure",
                "items": [
                    "Policy PDFs are chunked and searched. The model may quote and compress a retrieved clause. It may not state a clause that was not retrieved.",
                    "Weather, NOTAM, and operational records are turned into tags in the vocabulary of the policy.",
                    "A rule matches those tags to coverage and writes down the clause and the data source.",
                    "The team received the grand prize on 24 June 2026. I led the team and designed the analysis.",
                    "Rare compound causes still fall through the tag set, and a tag intersection is not an insurer's internal review. A labeled set of past claims is the missing evaluation.",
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


def home() -> str:
    thesis = publication(
        "Tool Augmented LLM Agent Based TMA Air Traffic Situation Awareness",
        "/research/sa4at/",
        "Nahyun Kim.",
        "M.S. thesis, Korea Aerospace University, 2026",
        "/research/sa4at/",
        "Tool-augmented language-model agent for terminal-area monitoring. On 45 expert-labeled scenarios at four Korean airports, the aircraft-state score is 91.9% higher than a raw-track baseline. The same maneuver summary raises false alarms on normal flights.",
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
                "Fully fine-tuned T5-base assigns the five-character Q-code from the Korean NOTAM remark. Accuracy is 0.98. The remaining gap is about the size of the label noise.",
                "/figures/notam-message.png",
                "A NOTAM message with the Q-code and remark marked",
            ),
            publication(
                "Multi-Modal Short to Mid Term Aircraft Trajectory Prediction",
                "/research/trajectory/",
                "Seungjin Lee, Nahyun Kim, and Keumjin Lee. Presenting author: Seungjin Lee.",
                "KSAS Spring Conference, 3 April 2025, pp. 373–374",
                dbpia("NODE12340730"),
                "The encoder reads the target track, nearby aircraft, and the flight plan. Horizontal MAE on x is 1.73 NM, about 20% below the strongest ablation.",
                "/figures/trajectory-model.png",
                "Trajectory encoder and flight-route encoder feeding a decoder",
            ),
        ]
    )
    fall_2024 = "\n".join(
        [
            publication(
                "Spatio-temporal graph neural network based sector demand forecasting",
                "/research/sector-demand/",
                "Seungjin Lee, Nahyun Kim, and Keumjin Lee.",
                "KSAS Fall Conference, November 2024, pp. 500–501",
                dbpia("NODE12061232"),
                "A flight-plan-aided graph transformer forecasts demand from 30 minutes to 2 hours and stays below LSTM, Transformer, STGCN, and ASTGCN at every horizon. At 2 hours, WMAPE is 40.12, against 52.33 for LSTM.",
                "/figures/sector-model.png",
                "Graph and temporal transformers combining past demand with flight plans",
            ),
            publication(
                "Estimating ATC Intervention Based on Aircraft Trajectory Using Graph Neural Network",
                "/research/atc-count/",
                "Seungjin Lee, Nahyun Kim, and Keumjin Lee.",
                "KSAS Fall Conference, 2024, pp. 290–291",
                dbpia("NODE12061131"),
                "A graph transformer estimates heading-instruction counts from trajectory alone. Test MAE is 0.545. A Seoul TMA case compares 54 aircraft and 187 estimated instructions before COVID with 26 and 77 after.",
                "/figures/gnn-model.png",
                "Graph transformer with gated residual connections",
            ),
        ]
    )
    fall_2023 = publication(
        "A Study on Longitudinal Separation Minima for UAM (Urban Air Mobility) Using Reich CRM (Collision Risk Model)",
        dbpia("NODE11657988"),
        "Juyoung Kim, Nahyun Kim, and Keumjin Lee.",
        "KSAS Fall Conference, 2023, pp. 563–564",
        dbpia("NODE11657988"),
        "Conference paper on longitudinal separation standards for urban air mobility, using the Reich collision risk model.",
        "/figures/uam-reich-crm.png",
        "Longitudinal collision risk curves and gamma buffers for UAM separation minima",
    )
    projects = "\n".join(
        [
            project(
                "Dec 2025 – Apr 2026",
                "SKAI: agentic monitoring for flight operations",
                "/research/skai/",
                "Startup · Aeronity, CTO",
                "Multi-agent monitor for dispatchers, covering track, voice, procedures, and schedule repair. Shown at the 2nd Aviation Day in 2025.",
                ["Startup", "Multi-agent"],
            ),
            project(
                "Jan 2026 – May 2026",
                "Flight-operations ontology",
                "/research/ontology/",
                "Aeronity",
                "Abnormal-procedure knowledge that the manuals leave implicit was encoded with constraints and queried in SPARQL. Routing improved only modestly. A map of concepts does not state which agent to call.",
                ["Ontology", "SPARQL"],
            ),
            project(
                "Jan 2025 – Feb 2025",
                "Self-RAG for aviation procedures",
                "/research/self-rag/",
                f'Internship · <a href="{SKT}">SK Telecom</a>, UAM Tech',
                "Procedure lookup where a commercial search product could not be used. Retrieval retries at a score of 0.65 or below by rewriting the query or changing the search. A labeled answer set is still open.",
                ["Internship", "Retrieval"],
            ),
        ]
    )
    body = f"""
    <section class="section" id="about">
      <h2>About</h2>
      <p>I am a researcher in the <a href="{LAB}">Air Transportation Modeling and Control Laboratory</a> at <a href="{KAU}">Korea Aerospace University</a>, working with Prof. Keumjin Lee. I build learning systems for operational decisions in air traffic, from a master's thesis on terminal-area situation awareness to conference papers, a startup system, and an internship on procedure retrieval.</p>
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
      <article class="entry">
        <div>
          <h3><a href="/research/aeroeye/">Grand prize, Land Transport AI Solution Challenge</a></h3>
          <p class="where">Team lead, with Hangyeol Seon and Taejung Kwon</p>
          <p>Aviation-insurance agent. The <a href="{LAB_NEWS}">laboratory news</a> records the prize.</p>
        </div>
        <p class="when">24 Jun 2026</p>
      </article>
      <article class="entry">
        <div>
          <h3>Excellence award, Naeilro hackathon</h3>
          <p class="where">Backend · flight, rail, and bus on an arrival day</p>
          <p>Joined a live flight with rail and bus for an arrival-day itinerary.</p>
        </div>
        <p class="when">14 Aug 2026</p>
      </article>
    </section>
    <section class="section" id="patent">
      <h2>Patent</h2>
      <article class="entry">
        <div>
          <h3><a href="/research/skai/">Hierarchical multi-agent reasoning apparatus and method based on a large language model</a></h3>
          <p class="where">Application 10-2026-0191749 · Korea Aerospace University Industry-Academic Cooperation Foundation</p>
          <p>Inventors: Nahyun Kim and Seungjin Lee. Filed on 7 October 2026. This is an application, not a granted patent.</p>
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
