"""Inline every screenshot and the logo into build/guide.html as data URIs, so the encrypted
payload is the ONLY place the guide exists on the public site (no stray image files).
Output: build/index.plain.html (git-ignored; never commit it)."""
import base64, pathlib, re
B = pathlib.Path(__file__).parent
page = (B / 'guide.html').read_text()
def inline(m):
    f = m.group(1); mime = 'image/png' if f.endswith('.png') else 'image/jpeg'
    return f'src="data:{mime};base64,{base64.b64encode((B / f).read_bytes()).decode()}"'
page, n = re.subn(r'src="(img/[^"]+\.(?:jpg|png))"', inline, page)
page = page.replace('<meta charset="utf-8">', '<meta charset="utf-8">\n<meta name="robots" content="noindex,nofollow,noarchive,nosnippet">', 1)
(B / 'index.plain.html').write_text(page)
print(f'inlined {n} images -> build/index.plain.html ({len(page):,} bytes)')
