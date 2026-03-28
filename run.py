import os
from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from rich import box
from datastore import DocumentStore
from rag import build_index, recommend

console = Console()
INDEX_PATH = "index.json"


def load_or_build_index() -> DocumentStore:
    """Load existing index or build a new one."""
    store = DocumentStore()
    if os.path.exists(INDEX_PATH):
        console.print("[dim]Loading existing music index...[/dim]")
        store.load(INDEX_PATH)
    else:
        console.print(Panel.fit(
            "[bold green]Building Music Index[/bold green]\n[dim]Embedding 100 songs — this takes about a minute...[/dim]",
            border_style="green"
        ))
        build_index(store, INDEX_PATH)
    return store


def display_recommendations(query: str, explanation: str, store: DocumentStore):
    """Display the recommendation results beautifully."""
    results = store.search(query, top_k=5)

    table = Table(box=box.ROUNDED, show_header=True, header_style="bold cyan")
    table.add_column("Song", width=25)
    table.add_column("Artist", width=20)
    table.add_column("Genre", width=15)
    table.add_column("Match", justify="center", width=8)

    for r in results:
        score = r["score"]
        score_color = "green" if score > 0.85 else "yellow" if score > 0.75 else "white"
        table.add_row(
            r["metadata"]["title"],
            r["metadata"]["artist"],
            r["metadata"]["genre"],
            f"[{score_color}]{score:.0%}[/{score_color}]"
        )

    console.print(table)
    console.print()
    console.print(Panel(
        explanation,
        title="[bold green]Why These Songs[/bold green]",
        border_style="green"
    ))


def main():
    console.print(Panel.fit(
        "[bold magenta]Music Recommendation Engine[/bold magenta]\n[dim]Powered by vector embeddings + Claude AI[/dim]",
        border_style="magenta"
    ))
    console.print()

    store = load_or_build_index()
    console.print()

    queries = [
        "upbeat songs for working out with high energy and driving beat",
        "sad emotional ballads about heartbreak and lost love",
        "funky danceable tracks with groove and brass",
        "dark moody hip-hop with introspective lyrics",
        "80s nostalgic synth driven pop",
    ]

    for query in queries:
        console.print(f"[bold yellow]Query:[/bold yellow] {query}")
        console.print()

        with console.status("[bold green]Finding recommendations...[/bold green]"):
            explanation = recommend(store, query)

        display_recommendations(query, explanation, store)
        console.print()
        console.rule(style="dim")
        console.print()


if __name__ == "__main__":
    main()