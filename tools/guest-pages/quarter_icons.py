G = "#e8b84b"; B = "#5b87f5"
def svg(body, size=26):
    return (f'<svg class="q-icon" width="{size}" height="{size}" viewBox="0 0 24 24" fill="none" stroke-width="1.7" '
            f'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false">{body}</svg>')
ICONS = {
 1: (f'<path d="M8 3c0 5 8 4.5 8 9s-8 4-8 9" stroke="{G}"/><path d="M16 3c0 5-8 4.5-8 9s8 4 8 9" stroke="{B}"/>'
     f'<path d="M9.2 5h5.6M10 10.2h4M10 13.8h4M9.2 19h5.6" stroke="{B}" stroke-width="1.3" opacity=".85"/>'),
 2: (f'<path d="M12 4.5V20M8.5 20h7" stroke="{B}"/><path d="M4.5 7.5h15" stroke="{G}"/><circle cx="12" cy="4" r="1.1" fill="{G}" stroke="none"/>'
     f'<path d="M4.5 7.5 2.3 13.5M4.5 7.5l2.2 6M17.3 13.5l2.2-6 2.2 6" stroke="{B}" stroke-width="1.3"/>'
     f'<path d="M2 13.5c.6 2.4 4.4 2.4 5 0ZM17 13.5c.6 2.4 4.4 2.4 5 0Z" stroke="{G}" fill="{G}" fill-opacity=".25"/>'),
 3: (f'<path d="M4 3.5V20h16.5" stroke="{B}"/>' + "".join(
     f'<circle cx="{x}" cy="{y}" r="1.35" fill="{G}" stroke="none"/>' for x, y in
     [(7.5, 16.5), (9.8, 13.8), (12, 15), (14.3, 11), (16.6, 9.2), (18.8, 6)])),
 4: (f'<ellipse cx="12" cy="12" rx="9.5" ry="3.7" stroke="{B}"/>'
     f'<ellipse cx="12" cy="12" rx="9.5" ry="3.7" stroke="{B}" transform="rotate(60 12 12)"/>'
     f'<ellipse cx="12" cy="12" rx="9.5" ry="3.7" stroke="{B}" transform="rotate(120 12 12)"/>'
     f'<circle cx="12" cy="12" r="2" fill="{G}" stroke="none"/>'),
}
def icon(q, size=26): return svg(ICONS[q], size)
