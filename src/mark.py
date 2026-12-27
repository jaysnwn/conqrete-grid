"""Woven lanes: two upright lanes and two crossing lanes, one of them blue."""
def _r(x, y, X, Y): return f"M{x} {y}H{X}V{Y}H{x}Z"
LANE = _r(25.5, 6, 42.5, 94) + _r(6, 57.5, 94, 74.5) + _r(57.5, 6, 74.5, 22) + _r(57.5, 46, 74.5, 94)
BP = _r(6, 25.5, 22, 42.5) + _r(46, 25.5, 94, 42.5)
def mark(cls="mk", lane="currentColor", box="#4c93ff"):
    return f'<svg class="{cls}" viewBox="6 6 88 88" aria-hidden="true"><path fill="{lane}" d="{LANE}"/><path class="bx" fill="{box}" d="{BP}"/></svg>'
def icon(r=14, sc=.44):
    o = 32 - 50 * sc
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" rx="{r}" fill="#0d0f14"/><g transform="translate({o} {o}) scale({sc})"><path fill="#fff" d="{LANE}"/><path fill="#4c93ff" d="{BP}"/></g></svg>'
