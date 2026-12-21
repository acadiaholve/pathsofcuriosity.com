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

# Other site icons in the same line style (gold + cobalt), used on the home page.
SITE_ICONS = {
 "map": (f'<path d="M3 6.5 9 4l6 2.5L21 4v13.5L15 20l-6-2.5L3 20Z" stroke="{B}"/><path d="M9 4v13.5M15 6.5V20" stroke="{B}" stroke-width="1.3"/>'
         f'<path d="M5 16.8C7.5 18 10.8 15.6 8.8 13.4S9.6 9.6 12.4 10.8 14.6 8.4 16.4 8.4" stroke="{G}" stroke-dasharray="1.6 1.6"/><circle cx="18" cy="8.5" r="1.4" fill="{G}" stroke="none"/>'),
 "spark": (f'<path d="M12 3.5c.6 4 1.9 5.9 6 6.5-4.1.6-5.4 2.5-6 6.5-.6-4-1.9-5.9-6-6.5 4.1-.6 5.4-2.5 6-6.5Z" stroke="{G}" fill="{G}" fill-opacity=".2"/>'
           f'<path d="M18.5 15.5c.3 1.6.9 2.2 2.5 2.5-1.6.3-2.2.9-2.5 2.5-.3-1.6-.9-2.2-2.5-2.5 1.6-.3 2.2-.9 2.5-2.5ZM5 16v4M3 18h4" stroke="{B}" stroke-width="1.4"/>'),
 "book": (f'<path d="M12 6.5C10 5 7 4.5 3.5 5v13.5c3.5-.5 6.5 0 8.5 1.5 2-1.5 5-2 8.5-1.5V5C17 4.5 14 5 12 6.5Z" stroke="{B}"/><path d="M12 6.5V20" stroke="{G}"/>'
          f'<path d="M6 9h3.5M6 12h3.5M14.5 9H18M14.5 12H18" stroke="{B}" stroke-width="1.2" opacity=".8"/>'),
 "compass": (f'<circle cx="12" cy="12" r="8.5" stroke="{B}"/><path d="M15.5 8.5 13.3 13.3 8.5 15.5l2.2-4.8Z" stroke="{G}" fill="{G}" fill-opacity=".3"/>'
             f'<path d="M12 3.5v1.8M12 18.7v1.8M3.5 12h1.8M18.7 12h1.8" stroke="{B}" stroke-width="1.3"/>'),
 "board": (f'<rect x="3" y="4" width="18" height="12" rx="1.5" stroke="{B}"/><path d="M12 16v4M8.5 20h7" stroke="{B}"/>'
           f'<path d="M6.5 12.5 9.5 9.5l3 2 4.5-4.5" stroke="{G}"/>'),
 "shield": (f'<path d="M12 3.5 19 6v5.5c0 4.3-2.9 7.6-7 9-4.1-1.4-7-4.7-7-9V6Z" stroke="{B}"/><path d="m8.8 12 2.3 2.3 4.3-4.6" stroke="{G}"/>'),
 "home": (f'<path d="M3.5 11 12 4l8.5 7" stroke="{B}"/><path d="M5.5 9.5V20h13V9.5" stroke="{B}"/><path d="M10 20v-5.5h4V20" stroke="{G}"/>'),
 "mail": (f'<rect x="3" y="5.5" width="18" height="13" rx="2" stroke="{B}"/><path d="m3.5 7 8.5 6 8.5-6" stroke="{G}"/>'),
}
def site_icon(name, size=24): return svg(SITE_ICONS[name], size)
