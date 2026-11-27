#!/usr/bin/env python3
"""
Static site generator for alecchendev.github.io
Converts markdown files to HTML using Jinja2 templates
"""

import os
import shutil
import re
import json
import subprocess
import sys
from html import unescape
from pathlib import Path
from datetime import datetime
from dataclasses import dataclass
from typing import List
import frontmatter
import markdown
from jinja2 import Environment, FileSystemLoader
from feedgen.feed import FeedGenerator
from gridterms import prepare_gridterms

# Configuration
CONTENT_DIR = Path("content")
TEMPLATE_DIR = Path("templates")
STATIC_DIR = Path("static")
OUTPUT_DIR = Path("public")
BASE_URL = "https://alecchen.dev"
SITE_TITLE = "Alec Chen's Website"
AUTHOR_NAME = "Alec Chen"
AUTHOR_EMAIL = "alecchendev@gmail.com"
KATEX_DIR = Path(__file__).resolve().parent / 'node_modules' / 'katex' / 'dist'
MATH_PATTERN = re.compile(
    r'<(span|div) class="arithmatex">(.*?)</\1>', re.DOTALL
)


@dataclass
class Page:
    """Represents a page/post with metadata and content"""
    filepath: Path
    title: str
    subtitle: str
    date: datetime
    content: str  # Rendered HTML
    url: str
    is_bundle: bool  # True if this is an index.md in a directory
    gridterms: dict | None = None
    unlisted: bool = False
    show_date: bool = True


def render_markdown(text: str) -> str:
    """Convert markdown to HTML with external link handling"""
    md = markdown.Markdown(extensions=[
        'extra',
        'codehilite',
        'fenced_code',
        'tables',
        'pymdownx.arithmatex'
    ], extension_configs={'pymdownx.arithmatex': {'generic': True}})
    html = md.convert(text)
    html = render_math(html)

    # Add target="_blank" rel="noopener" to external links
    html = re.sub(
        r'<a href="(https?://[^"]+)"',
        r'<a href="\1" target="_blank" rel="noopener"',
        html
    )

    return html


def render_math(html: str) -> str:
    """Replace protected math with KaTeX HTML and MathML at build time."""
    equations = [
        {'tex': unescape(match[2])[2:-2], 'displayMode': match[1] == 'div'}
        for match in MATH_PATTERN.finditer(html)
    ]
    if not equations:
        return html

    try:
        result = subprocess.run(
            ['node', str(Path(__file__).with_name('render_math.cjs').resolve())],
            input=json.dumps(equations), text=True, capture_output=True, check=True
        )
    except FileNotFoundError as error:
        raise RuntimeError('Math rendering requires Node.js and npm ci.') from error
    except subprocess.CalledProcessError as error:
        raise RuntimeError(f'Math rendering failed: {error.stderr.strip()}') from error

    rendered = iter(json.loads(result.stdout))
    return MATH_PATTERN.sub(lambda match: next(rendered), html)


def calculate_url(filepath: Path, base_path: Path) -> str:
    """Calculate relative URL for a page"""
    rel_path = filepath.relative_to(base_path)

    # Special case for _index.md (section index pages)
    if filepath.name == '_index.md':
        if rel_path.parent == Path('.'):
            return '/'
        return f'/{rel_path.parent}/'

    # Page bundles: index.md in a subdirectory
    # e.g., content/blog/my-post/index.md -> /blog/my-post/
    # Special case: content/index/index.md -> / (homepage)
    if filepath.name == 'index.md':
        if rel_path.parent == Path('index'):
            return '/'
        return f'/{rel_path.parent}/'

    # Regular standalone pages: /section/filename/
    stem = filepath.stem
    if rel_path.parent == Path('.'):
        return f'/{stem}/'
    return f'/{rel_path.parent}/{stem}/'


def get_output_path(url: str) -> Path:
    """Calculate output file path from URL"""
    if url.endswith('/'):
        return OUTPUT_DIR / url.lstrip('/') / 'index.html'
    # For .html files, create direct path
    return OUTPUT_DIR / url.lstrip('/')


def load_page(filepath: Path) -> Page:
    """Load a markdown file and parse frontmatter"""
    with open(filepath, 'r', encoding='utf-8') as f:
        post = frontmatter.load(f)

    title = post.get('title', '')
    subtitle = post.get('subtitle', '')
    date = post.get('date', datetime.now())
    try:
        content = render_markdown(post.content)
        content, gridterms = prepare_gridterms(content)
    except RuntimeError as error:
        raise RuntimeError(f'{filepath}: {error}') from error
    url = calculate_url(filepath, CONTENT_DIR)
    slug = post.get('slug')
    if slug:
        url = f"{url.rstrip('/').rsplit('/', 1)[0]}/{slug}/"
    is_bundle = filepath.name == 'index.md' and filepath.parent != CONTENT_DIR

    return Page(
        filepath=filepath,
        title=title,
        subtitle=subtitle,
        date=date,
        content=content,
        url=url,
        is_bundle=is_bundle,
        gridterms=gridterms,
        unlisted=post.get('unlisted', False),
        show_date=post.get('show_date', True)
    )


def collect_pages() -> List[Page]:
    """Collect all markdown files from content directory"""
    print("Collecting pages...")
    pages = []

    for md_file in CONTENT_DIR.rglob('*.md'):
        page = load_page(md_file)
        pages.append(page)
        print(f"  Found: {md_file.relative_to(CONTENT_DIR)}")

    print(f"Collected {len(pages)} pages\n")
    return pages


def render_homepage(jinja_env: Environment, pages: List[Page]):
    """Render the homepage"""
    print("Rendering homepage...")

    # Find the homepage (content/index/index.md)
    home_page = next(
        (p for p in pages if p.url == '/'),
        None
    )

    if not home_page:
        print("  Warning: No homepage found in content/")
        return

    template = jinja_env.get_template('index.html')
    html = template.render(
        site_title=SITE_TITLE,
        content=home_page.content,
        has_math='class="katex"' in home_page.content
    )

    output_file = OUTPUT_DIR / 'index.html'
    output_file.parent.mkdir(parents=True, exist_ok=True)
    output_file.write_text(html, encoding='utf-8')

    # Copy homepage bundle resources (images)
    copy_page_resources(home_page)

    print(f"  Created: {output_file}\n")


def render_blog_list(jinja_env: Environment, pages: List[Page]) -> List[Page]:
    """Render blog index page"""
    print("Rendering blog list...")

    # Get all blog posts, sorted by date (newest first)
    blog_posts = [p for p in pages if 'blog' in str(p.filepath.parent)]
    blog_posts = [p for p in blog_posts if p.filepath.name != '_index.md' and not p.unlisted]
    blog_posts.sort(key=lambda p: p.date, reverse=True)

    print(f"  Found {len(blog_posts)} blog posts")

    template = jinja_env.get_template('blog.html')
    html = template.render(
        site_title=SITE_TITLE,
        pages=blog_posts
    )

    output_file = OUTPUT_DIR / 'blog' / 'index.html'
    output_file.parent.mkdir(parents=True, exist_ok=True)
    output_file.write_text(html, encoding='utf-8')
    print(f"  Created: {output_file}\n")

    return blog_posts


def render_devlog_list(jinja_env: Environment, pages: List[Page]):
    """Render dev-log index and month pages"""
    print("Rendering dev-log list...")

    # Get all dev-log entries
    devlog_posts = [p for p in pages if 'dev-log' in str(p.filepath.parent)]
    devlog_posts = [p for p in devlog_posts if p.filepath.name != '_index.md' and not p.unlisted]

    # Validate date format and sort by date
    for page in devlog_posts:
        if page.is_bundle:
            date_str = page.filepath.parent.name
        else:
            date_str = page.filepath.stem
        assert re.match(r'^\d{4}-\d{2}-\d{2}$', date_str), \
            f"Invalid date format in: {page.filepath.relative_to(CONTENT_DIR)}. Expected YYYY-MM-DD"

    devlog_posts.sort(key=lambda p: p.date, reverse=True)

    # Copy bundle resources to month directory (YYYY-MM/ instead of YYYY-MM-DD/)
    for page in devlog_posts:
        if not page.is_bundle:
            continue
        bundle_dir = page.filepath.parent
        month_dir = OUTPUT_DIR / 'dev-log' / bundle_dir.name[:7]
        for item in bundle_dir.iterdir():
            if item.is_file() and item.suffix != '.md':
                dest = month_dir / item.name
                dest.parent.mkdir(parents=True, exist_ok=True)
                shutil.copy2(item, dest)

    print(f"  Found {len(devlog_posts)} dev-log entries")

    month_names = ['January', 'February', 'March', 'April', 'May', 'June',
                   'July', 'August', 'September', 'October', 'November', 'December']
    
    # Group entries by month
    months_data = {}
    for page in devlog_posts:
        # Derive date string from filename or parent directory (for bundles)
        date_str = page.filepath.parent.name if page.is_bundle else page.filepath.stem
        month_key = date_str[:7]
        year, month = month_key.split('-')
        if month_key not in months_data:
            months_data[month_key] = {
                "title": f"{month_names[int(month)-1]} {year}",
                "url": f"/dev-log/{month_key}/",
                "entries": [],
                "count": 0
            }
        months_data[month_key]["entries"].append(page)
        months_data[month_key]["count"] += 1

    # Sort months in reverse chronological order
    sorted_months = dict(sorted(months_data.items(), key=lambda x: x[0], reverse=True))

    template = jinja_env.get_template('dev-log.html')

    # Render base dev-log page (month listing)
    html = template.render(
        site_title=SITE_TITLE,
        months=sorted_months,
        month_key=None,  # Indicates base page
        entries=None,
        month_title=None
    )

    output_file = OUTPUT_DIR / 'dev-log' / 'index.html'
    output_file.parent.mkdir(parents=True, exist_ok=True)
    output_file.write_text(html, encoding='utf-8')
    print(f"  Created: {output_file}")

    # Render individual month pages
    for month_key, month_data in sorted_months.items():
        # Sort entries within month by date (newest first)
        month_entries = sorted(month_data["entries"], key=lambda p: p.date, reverse=True)

        html = template.render(
            site_title=SITE_TITLE,
            months=sorted_months,
            month_key=month_key,
            entries=month_entries,
            month_title=month_data["title"],
            has_math=any('class="katex"' in page.content for page in month_entries)
        )

        output_file = OUTPUT_DIR / 'dev-log' / month_key / 'index.html'
        output_file.parent.mkdir(parents=True, exist_ok=True)
        output_file.write_text(html, encoding='utf-8')
        print(f"  Created: {output_file}")

    print(f"  Generated {len(sorted_months) + 1} dev-log pages\n")


def copy_page_resources(page: Page):
    """Copy images and other resources for page bundles"""
    if not page.is_bundle:
        return

    bundle_dir = page.filepath.parent
    output_dir = get_output_path(page.url).parent

    # Copy all files except the markdown file itself
    for item in bundle_dir.iterdir():
        if item.is_file() and item.suffix != '.md':
            dest = output_dir / item.name
            dest.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(item, dest)


def render_single_pages(jinja_env: Environment, pages: List[Page]):
    """Render all individual pages/posts"""
    print("Rendering individual pages...")

    template = jinja_env.get_template('single.html')
    count = 0

    for page in pages:
        # Skip index pages (already handled separately)
        if page.filepath.name == '_index.md' or page.url == '/':
            continue

        # Skip dev-log entries (they're only shown in month pages)
        if 'dev-log' in str(page.filepath.parent) and not page.unlisted:
            continue

        html = template.render(
            site_title=SITE_TITLE,
            title=page.title,
            subtitle=page.subtitle,
            content=page.content,
            has_math='class="katex"' in page.content,
            date=page.date,
            canonical_url=f"{BASE_URL}{page.url}",
            gridterms=page.gridterms,
            unlisted=page.unlisted,
            show_date=page.show_date
        )

        output_file = get_output_path(page.url)
        output_file.parent.mkdir(parents=True, exist_ok=True)
        output_file.write_text(html, encoding='utf-8')

        # Copy bundle resources (images, etc.)
        copy_page_resources(page)

        count += 1

    print(f"  Created {count} pages\n")


def generate_rss(posts: List[Page], section: str = ''):
    """Generate RSS feed for a section"""
    print(f"Generating RSS feed for {section or 'site'}...")

    fg = FeedGenerator()
    fg.id(BASE_URL)
    fg.title(SITE_TITLE if not section else f"{SITE_TITLE} - {section.title()}")
    fg.author({'name': AUTHOR_NAME, 'email': AUTHOR_EMAIL})
    fg.link(href=BASE_URL, rel='alternate')
    fg.subtitle(f"Personal website and blog by {AUTHOR_NAME}")
    fg.language('en')

    # Add entries (limit to most recent 20)
    for post in posts[:20]:
        fe = fg.add_entry()
        fe.id(f"{BASE_URL}{post.url}")
        fe.title(post.title)
        fe.link(href=f"{BASE_URL}{post.url}")
        fe.published(post.date)
        fe.updated(post.date)
        fe.content(post.content, type='html')

    # Write RSS file
    if section:
        output_file = OUTPUT_DIR / section / 'index.xml'
    else:
        output_file = OUTPUT_DIR / 'index.xml'

    output_file.parent.mkdir(parents=True, exist_ok=True)
    fg.rss_file(str(output_file))
    print(f"  Created: {output_file}\n")


def copy_static_assets():
    """Copy static files to output directory"""
    print("Copying static assets...")

    if not STATIC_DIR.exists():
        print("  No static directory found\n")
        return

    for item in STATIC_DIR.rglob('*'):
        if item.is_file():
            rel_path = item.relative_to(STATIC_DIR)
            dest = OUTPUT_DIR / rel_path
            dest.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(item, dest)
            print(f"  Copied: {rel_path}")

    print()


def copy_math_assets():
    """Self-host KaTeX styles and fonts; its JavaScript stays in the build."""
    output_dir = OUTPUT_DIR / 'katex'
    output_dir.mkdir(parents=True, exist_ok=True)
    shutil.copy2(KATEX_DIR / 'katex.min.css', output_dir)
    shutil.copytree(KATEX_DIR / 'fonts', output_dir / 'fonts')
    shutil.copy2(KATEX_DIR.parent / 'LICENSE', output_dir)


def clean_output():
    """Remove existing output directory"""
    if OUTPUT_DIR.exists():
        shutil.rmtree(OUTPUT_DIR)
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)


def build():
    """Run the full build process"""
    print("=" * 60)
    print("Building site...")
    print("=" * 60 + "\n")

    # Setup Jinja2
    jinja_env = Environment(loader=FileSystemLoader(TEMPLATE_DIR))

    # Clean and prepare
    if not (KATEX_DIR / 'katex.min.css').exists():
        raise RuntimeError('Missing KaTeX build dependency. Run npm ci first.')
    subprocess.run([
        sys.executable,
        str(Path(__file__).resolve().parent / 'diagrams' / 'grid-ownership' / 'build.py')
    ], check=True)
    clean_output()

    # Collect all pages
    pages = collect_pages()

    # Render pages
    render_homepage(jinja_env, pages)
    blog_posts = render_blog_list(jinja_env, pages)
    render_devlog_list(jinja_env, pages)
    render_single_pages(jinja_env, pages)

    # Generate RSS feeds
    all_posts = sorted(
        [p for p in pages if p.filepath.name != '_index.md' and not p.unlisted],
        key=lambda p: p.date,
        reverse=True
    )
    generate_rss(all_posts)
    generate_rss(blog_posts, 'blog')

    # Copy static assets
    copy_static_assets()
    if any('class="katex"' in page.content for page in pages):
        copy_math_assets()

    print("=" * 60)
    print("Build complete!")
    print("=" * 60)
    print(f"Output directory: {OUTPUT_DIR.absolute()}")


if __name__ == '__main__':
    build()
