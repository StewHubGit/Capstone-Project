"""Convert saved source tables to reviewable text using only the standard library."""
from html.parser import HTMLParser
from pathlib import Path


class Tables(HTMLParser):
    def __init__(self):
        super().__init__()
        self.rows, self.row, self.cell = [], [], []
        self.in_cell = False

    def handle_starttag(self, tag, attrs):
        if tag == 'tr':
            self.row = []
        if tag in ('td', 'th'):
            self.cell, self.in_cell = [], True

    def handle_data(self, data):
        if self.in_cell:
            self.cell.append(data)

    def handle_endtag(self, tag):
        if tag in ('td', 'th'):
            self.row.append(' '.join(' '.join(self.cell).split()))
            self.in_cell = False
        if tag == 'tr':
            line = ' | '.join(x for x in self.row if x)
            if line:
                self.rows.append(line)


def main():
    for path in (Path(__file__).parent / 'evidence').glob('*.html'):
        parser = Tables()
        parser.feed(path.read_text(encoding='utf-8'))
        path.with_suffix('.tables.txt').write_text('\n'.join(parser.rows), encoding='utf-8')


if __name__ == '__main__':
    main()
