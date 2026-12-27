LANE='M71 8H92V68A24 24 0 0168 92H8V72H63A8 8 0 0071 64Z';BOX=(8,8,54,54,8)
BP='M16 8H54A8 8 0 0162 16V54A8 8 0 0154 62H16A8 8 0 018 54V16A8 8 0 0116 8Z'
def mark(cls='mk',lane='currentColor',box='#4c93ff'):
    return f'<svg class="{cls}" viewBox="8 8 84 84" aria-hidden="true"><path fill="{lane}" d="{LANE}"/><path class="bx" fill="{box}" d="{BP}"/></svg>'
def icon(r=14,sc=.42):
    o=32-50*sc
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" rx="{r}" fill="#0d0f14"/><g transform="translate({o} {o}) scale({sc})"><path fill="#fff" d="{LANE}"/><path fill="#4c93ff" d="{BP}"/></g></svg>'
