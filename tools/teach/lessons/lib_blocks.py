"""Short ways to write a question with answer lines and a table to fill in."""
def q(text, n=1): return ("q", text, n)
def grid(rows, widths=None, h=0, head=True): return ("table", rows, dict(kind="grid", widths=widths, h=h, head=head))
def light(rows, widths=None, head=True): return ("table", rows, dict(kind="light", widths=widths, h=0, head=head))
