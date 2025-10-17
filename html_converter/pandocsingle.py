import sys
import os
import subprocess
from bs4 import BeautifulSoup

def get_default_pandoc_command(in_path, out_path, debug=True):
    """Generates the default Pandoc command."""
    command = [
        "pandoc", 
        in_path,
        "-f", "markdown",
        "-t", "html",
        "-s",
        "-o", out_path,
        "--katex"
    ]
    if debug:
        print("Generated Pandoc command:", " ".join(command))
    return command

def execute_terminal_command(command):
    """Executes a terminal command and handles errors."""
    try:
        result = subprocess.run(
            command, 
            capture_output=True,  # Capture stdout and stderr
            text=True,            # Decode the output as text
            check=True            # Raise an exception for non-zero exit codes
        )
        print("Conversion successful!")
        if result.stdout:
            print(result.stdout)
    except subprocess.CalledProcessError as e:
        print("An error occurred during conversion:")
        if e.stderr:
            print(e.stderr)
        sys.exit(1)

def replace_style(converted_html_file, style_file, debug=False):
    """Replaces or appends style content in the HTML file."""
    if not os.path.isfile(converted_html_file):
        print(f"Error: HTML file not found: {converted_html_file}")
        return

    if not os.path.isfile(style_file):
        print(f"Error: Style file not found: {style_file}")
        return

    if debug:
        print(f"Replacing style in {converted_html_file} using {style_file}...")

    def read_css_file(css_file_path):
        """Reads the contents of the CSS file."""
        with open(css_file_path, 'r', encoding='utf-8') as css_file:
            return css_file.read()

    def insert_css_into_html(html_file_path, css_content):
        """Inserts CSS content into the HTML file."""
        with open(html_file_path, 'r', encoding='utf-8') as html_file:
            soup = BeautifulSoup(html_file, 'html.parser')
            head_tag = soup.head

            if head_tag:
                style_tag = soup.find('style')
                if style_tag:
                    style_tag.string = (style_tag.string or '') + '\n' + css_content
                else:
                    new_style_tag = soup.new_tag('style')
                    new_style_tag.string = css_content
                    head_tag.append(new_style_tag)

        with open(html_file_path, 'w', encoding='utf-8') as html_file:
            html_file.write(str(soup))

    css_content = read_css_file(style_file)
    insert_css_into_html(converted_html_file, css_content)

    if debug:
        print("Style successfully added.")

def default_pandoc_convert(in_path, out_path, style_file):
    """Converts a Markdown file to HTML and applies styles."""
    print(f"Converting {in_path} to {out_path}...")
    command = get_default_pandoc_command(in_path, out_path)
    execute_terminal_command(command)
    replace_style(out_path, style_file)
    return out_path

def main():
    if len(sys.argv) < 2:
        print("Usage: python script.py <input_file> [output_file] [style_file]")
        sys.exit(1)

    in_path = sys.argv[1]

    if not os.path.isfile(in_path):
        print(f"Error: Input file not found: {in_path}")
        sys.exit(1)

    out_path = ""
    if len(sys.argv) > 2:
        out_path = sys.argv[2]
        if os.path.basename(out_path).lower() in {"default", "_"}:
            out_path = os.path.join(
                os.path.dirname(out_path),
                f"{os.path.splitext(os.path.basename(in_path))[0]}.html"
            )
    else:
        out_path = f"{os.path.splitext(in_path)[0]}.html"

    style_file = sys.argv[3] if len(sys.argv) > 3 else "./style.css"

    out_path = default_pandoc_convert(in_path, out_path, style_file)
    print(f"File saved at {out_path}")

if __name__ == "__main__":
    main()