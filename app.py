import gradio as gr
from agents.research_agent import ResearchAgent
from agents.summarizer_agent import SummarizerAgent
from agents.report_agent import ReportAgent

researcher = ResearchAgent()
summarizer = SummarizerAgent()
reporter = ReportAgent()

def run_research(topic, num_results, style):
    topic = (topic or "").strip()
    if not topic:
        return "Please enter a research topic.", "", ""
    try:
        sources = researcher.run(topic, int(num_results))
        if not sources:
            return "No web results found. Try a broader topic or check your internet connection.", "", ""
        summaries = summarizer.run(topic, sources)
        report = reporter.run(topic, summaries, sources, style)
        source_text = "\n\n".join(
            f"{i+1}. {s['title']}\n{s['url']}\n{s.get('snippet','')}"
            for i, s in enumerate(sources)
        )
        summary_text = "\n\n".join(f"• {item}" for item in summaries)
        return summary_text, report, source_text
    except Exception as exc:
        return f"Research failed: {exc}", "", ""

with gr.Blocks(title="AI Research Assistant", theme=gr.themes.Soft()) as demo:
    gr.Markdown("# 🔎 AI Research Assistant\nA simple multi-agent research workflow: **Web Researcher → Summarizer → Report Writer**.")
    with gr.Row():
        topic = gr.Textbox(label="Research topic", placeholder="e.g. Applications of small language models in healthcare", lines=2)
        count = gr.Slider(3, 10, value=5, step=1, label="Number of web sources")
    style = gr.Dropdown(["Academic", "Business", "Beginner-friendly"], value="Academic", label="Report style")
    run = gr.Button("Research this topic", variant="primary")
    with gr.Tab("Key findings"):
        findings = gr.Markdown()
    with gr.Tab("Structured report"):
        report = gr.Markdown()
    with gr.Tab("Sources"):
        sources = gr.Markdown()
    run.click(run_research, inputs=[topic, count, style], outputs=[findings, report, sources])
    gr.Examples(
        examples=[
            ["Recent advances in generative AI", 5, "Academic"],
            ["How retrieval augmented generation works", 5, "Beginner-friendly"],
            ["AI applications in precision agriculture", 6, "Business"],
        ],
        inputs=[topic, count, style],
    )

if __name__ == "__main__":
    demo.launch()
